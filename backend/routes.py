from flask import Blueprint, request, jsonify
from models import db, Article

api = Blueprint("api", __name__, url_prefix="/api")

@api.route("/articles", methods=["GET"])
def get_articles():
    articles = Article.query.all()
    return jsonify([
        {"id": a.id, "title": a.title, "content": a.content}
        for a in articles
    ])

@api.route("/articles", methods=["POST"])
def add_article():
    data = request.get_json()
    article = Article(
        title=data["title"],
        content=data["content"]
    )
    db.session.add(article)
    db.session.commit()
    return jsonify({"message": "Article added", "id": article.id}), 201
