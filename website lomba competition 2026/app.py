"""
Consensus AI Scientific Search Platform - Flask Backend Server.
"""

from __future__ import annotations

import os
from flask import Flask, Response, jsonify, render_template, request
from flask_cors import CORS

from services.academic_search import (
    answer_copilot_question,
    fetch_related_papers,
    search_papers,
)
from services.exporter import export_bibtex, export_csv, export_markdown, export_pdf
from services.storage import Storage


def create_app(db_path: str | None = None) -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    CORS(app)

    storage = Storage(db_path) if db_path else Storage()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify({
            "status": "ok",
            "databases": ["OpenAlex (250M+ works)", "Europe PMC / PubMed (44M+ works)", "Crossref (150M+ works)"],
        })

    @app.post("/api/search")
    def api_search():
        payload = request.get_json(silent=True) or {}
        query = (payload.get("query") or "").strip()
        if not query:
            return jsonify({"error": "Query cannot be empty"}), 400

        settings = storage.get_settings()
        mode = payload.get("mode", "pro")
        year_from = payload.get("year_from")
        if year_from is not None and str(year_from).isdigit():
            year_from = int(year_from)
        else:
            year_from = None

        min_citations = payload.get("min_citations", 0)
        min_citations = int(min_citations) if str(min_citations).isdigit() else 0

        lang = payload.get("lang") or settings.get("lang", "id")
        llm_key = settings.get("llm_api_key", "")

        result = search_papers(
            query=query,
            mode=mode,
            year_from=year_from,
            study_type_filter=payload.get("study_type"),
            open_access_only=bool(payload.get("open_access_only", False)),
            min_citations=min_citations,
            sort_by=payload.get("sort_by", "relevance"),
            lang=lang,
            llm_api_key=llm_key,
        )

        if "error" in result:
            return jsonify(result), 400

        verdict = (result.get("consensus_meter") or {}).get("verdict", "")
        storage.add_history(query=query, mode=mode, result_count=result.get("total_results", 0), verdict=verdict)
        return jsonify(result)

    @app.post("/api/paper/related")
    def api_related_papers():
        payload = request.get_json(silent=True) or {}
        openalex_id = (payload.get("openalex_id") or "").strip()
        title = (payload.get("title") or "").strip()
        papers = fetch_related_papers(openalex_id=openalex_id, title=title)
        return jsonify({"papers": papers})

    @app.post("/api/chat")
    def api_chat():
        payload = request.get_json(silent=True) or {}
        question = (payload.get("question") or "").strip()
        papers = payload.get("papers") or []
        if not question:
            return jsonify({"error": "Question cannot be empty"}), 400
        settings = storage.get_settings()
        lang = payload.get("lang") or settings.get("lang", "id")
        reply = answer_copilot_question(
            question=question,
            papers=papers,
            lang=lang,
            llm_api_key=settings.get("llm_api_key", ""),
        )
        return jsonify(reply)

    # --- Lists ---
    @app.get("/api/lists")
    def api_get_lists():
        return jsonify({"lists": storage.get_lists()})

    @app.post("/api/lists")
    def api_create_list():
        payload = request.get_json(silent=True) or {}
        name = (payload.get("name") or "").strip()
        description = (payload.get("description") or "").strip()
        if not name:
            return jsonify({"error": "List name is required"}), 400
        try:
            created = storage.create_list(name, description)
            return jsonify({"list": created}), 201
        except Exception as exc:
            return jsonify({"error": str(exc)}), 400

    @app.delete("/api/lists/<int:list_id>")
    def api_delete_list(list_id: int):
        ok = storage.delete_list(list_id)
        if not ok:
            return jsonify({"error": "List not found"}), 404
        return jsonify({"deleted": True})

    # --- Saved Papers ---
    @app.get("/api/saved")
    def api_get_saved():
        list_id = request.args.get("list_id")
        lid = int(list_id) if list_id and list_id.isdigit() else None
        return jsonify({"items": storage.get_saved_papers(lid)})

    @app.post("/api/saved")
    def api_save_paper():
        payload = request.get_json(silent=True) or {}
        list_id = payload.get("list_id")
        paper = payload.get("paper")
        note = payload.get("note", "")
        if not list_id or not isinstance(paper, dict):
            return jsonify({"error": "list_id and paper are required"}), 400
        saved = storage.save_paper(int(list_id), paper, note)
        return jsonify({"saved": saved}), 201

    @app.patch("/api/saved/<int:saved_id>")
    def api_update_saved_note(saved_id: int):
        payload = request.get_json(silent=True) or {}
        note = payload.get("note", "")
        ok = storage.update_paper_note(saved_id, note)
        if not ok:
            return jsonify({"error": "Saved paper not found"}), 404
        return jsonify({"updated": True})

    @app.delete("/api/saved/<int:saved_id>")
    def api_delete_saved(saved_id: int):
        ok = storage.remove_saved_paper(saved_id)
        if not ok:
            return jsonify({"error": "Saved paper not found"}), 404
        return jsonify({"deleted": True})

    # --- Search History ---
    @app.get("/api/history")
    def api_get_history():
        return jsonify({"history": storage.get_history()})

    @app.delete("/api/history")
    def api_clear_history():
        storage.clear_history()
        return jsonify({"cleared": True})

    # --- Settings ---
    @app.get("/api/settings")
    def api_get_settings():
        s = storage.get_settings()
        # Mask API key when returning to frontend
        masked = ("*" * 8 + s["llm_api_key"][-4:]) if len(s.get("llm_api_key", "")) > 4 else ""
        return jsonify({
            "lang": s.get("lang", "id"),
            "theme": s.get("theme", "light"),
            "has_api_key": bool(s.get("llm_api_key")),
            "api_key_masked": masked,
        })

    @app.post("/api/settings")
    def api_update_settings():
        payload = request.get_json(silent=True) or {}
        updates: dict[str, str] = {}
        if "lang" in payload and payload["lang"] in ("id", "en"):
            updates["lang"] = payload["lang"]
        if "theme" in payload and payload["theme"] in ("light", "dark"):
            updates["theme"] = payload["theme"]
        if "llm_api_key" in payload:
            updates["llm_api_key"] = str(payload["llm_api_key"]).strip()
        s = storage.update_settings(updates)
        return jsonify({
            "lang": s.get("lang", "id"),
            "theme": s.get("theme", "light"),
            "has_api_key": bool(s.get("llm_api_key")),
        })

    # --- Export ---
    @app.post("/api/export/<fmt>")
    def api_export(fmt: str):
        payload = request.get_json(silent=True) or {}
        papers = payload.get("papers") or []
        query = payload.get("query") or "Consensus_Research"
        synthesis = payload.get("synthesis")

        fmt_lower = fmt.lower()
        if fmt_lower == "csv":
            data = export_csv(papers)
            return Response(data, mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=consensus_results.csv"})
        if fmt_lower in ("bib", "bibtex"):
            data = export_bibtex(papers)
            return Response(data, mimetype="application/x-bibtex", headers={"Content-Disposition": "attachment; filename=consensus_citations.bib"})
        if fmt_lower in ("md", "markdown"):
            data = export_markdown(query, synthesis, papers)
            return Response(data, mimetype="text/markdown", headers={"Content-Disposition": "attachment; filename=consensus_report.md"})
        if fmt_lower == "pdf":
            data = export_pdf(query, synthesis, papers)
            return Response(data, mimetype="application/pdf", headers={"Content-Disposition": "attachment; filename=consensus_report.pdf"})
        return jsonify({"error": f"Unsupported format: {fmt}"}), 400

    return app


app = create_app()

if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "5050"))
    try:
        from waitress import serve
        print(f"Starting Consensus AI production server (Waitress) on http://{host}:{port}")
        serve(app, host=host, port=port, threads=8)
    except ImportError:
        app.run(host=host, port=port, debug=False)
