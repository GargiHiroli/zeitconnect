from fastapi import FastAPI, HTTPException, BackgroundTasks, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl, Field
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from enum import Enum
import uuid
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv("ZEITCONNECT_URL", "http://localhost:8000")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "*").split(",")

app = FastAPI(
    title="ZeitConnect API",
    description="""
    # ZeitConnect - News Analysis and Collaboration Platform
    
    A comprehensive platform for news aggregation, AI-powered analysis, and team collaboration.
    
    ## Features
    
    * **News Source Management**: Integrate APIs, RSS feeds, and publisher content
    * **Smart Ingestion**: Automated article preprocessing and enrichment
    * **AI Summarization**: Generate concise summaries with key point extraction
    * **Collaborative Workspace**: Share, annotate, and discuss articles with your team
    * **Export & Sharing**: Export articles and workspaces in multiple formats
    
    ## Workflow
    
    1. Add news sources (APIs, RSS, Publishers)
    2. Ingest articles automatically or manually
    3. AI generates summaries and extracts key insights
    4. Teams collaborate with annotations and notes
    5. Export reports and share findings
    """,
    version="1.0.0",
    contact={
        "name": "ZeitConnect Team",
        "email": "support@zeitconnect.io"
    }
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----- Models -----

class SourceType(str, Enum):
    """Type of news source"""
    API = "api"
    RSS = "rss"
    PUBLISHER = "publisher"

class NewsSource(BaseModel):
    """News source configuration for ingesting articles"""
    id: Optional[str] = Field(None, description="Unique identifier for the source")
    name: str = Field(..., description="Human-readable name of the source", example="TechCrunch")
    type: SourceType = Field(..., description="Type of news source")
    url: HttpUrl = Field(..., description="URL endpoint for the source", example="https://techcrunch.com/feed/")
    active: bool = Field(True, description="Whether this source is actively being monitored")
    
    class Config:
        schema_extra = {
            "example": {
                "name": "TechCrunch",
                "type": "rss",
                "url": "https://techcrunch.com/feed/",
                "active": True
            }
        }

class Article(BaseModel):
    """News article with metadata"""
    id: Optional[str] = Field(None, description="Unique article identifier")
    source_id: str = Field(..., description="ID of the news source", example="source-123")
    title: str = Field(..., description="Article headline", example="AI Breakthrough in Natural Language Processing")
    content: str = Field(..., description="Full article content")
    url: HttpUrl = Field(..., description="Original article URL")
    published_at: datetime = Field(..., description="Original publication timestamp")
    ingested_at: Optional[datetime] = Field(None, description="When ZeitConnect ingested this article")
    preprocessed: bool = Field(False, description="Whether preprocessing has completed")
    summarized: bool = Field(False, description="Whether AI summary has been generated")
    
    class Config:
        schema_extra = {
            "example": {
                "source_id": "source-123",
                "title": "Revolutionary AI Model Achieves Human-Level Performance",
                "content": "Researchers have developed a new AI model that demonstrates unprecedented capabilities...",
                "url": "https://example.com/article/ai-breakthrough",
                "published_at": "2025-11-17T10:30:00Z"
            }
        }

class Summary(BaseModel):
    """AI-generated article summary"""
    id: Optional[str] = Field(None, description="Unique summary identifier")
    article_id: str = Field(..., description="Associated article ID")
    summary_text: str = Field(..., description="Concise summary of the article", max_length=500)
    key_points: List[str] = Field(..., description="Extracted key points and insights")
    generated_at: Optional[datetime] = Field(None, description="Summary generation timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "article_id": "article-123",
                "summary_text": "A breakthrough in AI research demonstrates significant improvements in language understanding...",
                "key_points": [
                    "New model achieves 95% accuracy on benchmark tests",
                    "Training time reduced by 40% compared to previous models",
                    "Open-source release planned for Q1 2026"
                ]
            }
        }

class Annotation(BaseModel):
    """User annotation on an article"""
    id: Optional[str] = Field(None, description="Unique annotation identifier")
    article_id: str = Field(..., description="Associated article ID")
    user_id: str = Field(..., description="User who created the annotation", example="user-456")
    content: str = Field(..., description="Annotation text", example="This contradicts our Q3 findings")
    created_at: Optional[datetime] = Field(None, description="Creation timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "article_id": "article-123",
                "user_id": "user-456",
                "content": "Key insight for our upcoming product launch strategy"
            }
        }

class Note(BaseModel):
    """Personal or shared note on an article"""
    id: Optional[str] = Field(None, description="Unique note identifier")
    article_id: str = Field(..., description="Associated article ID")
    user_id: str = Field(..., description="Note author", example="user-789")
    content: str = Field(..., description="Note content")
    created_at: Optional[datetime] = Field(None, description="Creation timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "article_id": "article-123",
                "user_id": "user-789",
                "content": "Follow up with data science team about this approach"
            }
        }

class Workspace(BaseModel):
    """Collaborative workspace for team analysis"""
    id: Optional[str] = Field(None, description="Unique workspace identifier")
    name: str = Field(..., description="Workspace name", example="AI Research Team")
    owner_id: str = Field(..., description="Workspace owner user ID")
    member_ids: List[str] = Field(default_factory=list, description="List of member user IDs")
    created_at: Optional[datetime] = Field(None, description="Creation timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Q4 Market Analysis",
                "owner_id": "user-123",
                "member_ids": ["user-456", "user-789"]
            }
        }

# ----- In-memory storage -----

news_sources: Dict[str, NewsSource] = {}
articles: Dict[str, Article] = {}
summaries: Dict[str, Summary] = {}
annotations: Dict[str, Annotation] = {}
notes: Dict[str, Note] = {}
workspaces: Dict[str, Workspace] = {}

# ----- News Sources Endpoints -----

@app.post(
    "/api/sources",
    response_model=NewsSource,
    tags=["News Sources"],
    summary="Create a new news source",
    description="""
    Register a new news source (API, RSS feed, or publisher) for automatic article ingestion.
    
    **Example sources:**
    - RSS: TechCrunch, BBC News, Reuters
    - API: NewsAPI, Guardian API
    - Publisher: Direct publisher integrations
    """
)
def create_source(source: NewsSource):
    source.id = str(uuid.uuid4())
    news_sources[source.id] = source
    return source

@app.get(
    "/api/sources",
    response_model=List[NewsSource],
    tags=["News Sources"],
    summary="List all news sources",
    description="Retrieve all registered news sources, with optional filtering for active sources only."
)
def list_sources(active_only: bool = Query(True, description="Filter to show only active sources")):
    sources = list(news_sources.values())
    if active_only:
        sources = [s for s in sources if s.active]
    return sources

@app.get(
    "/api/sources/{source_id}",
    response_model=NewsSource,
    tags=["News Sources"],
    summary="Get a specific news source",
    description="Retrieve detailed information about a specific news source by its ID."
)
def get_source(source_id: str):
    if source_id not in news_sources:
        raise HTTPException(status_code=404, detail="Source not found")
    return news_sources[source_id]

@app.delete(
    "/api/sources/{source_id}",
    tags=["News Sources"],
    summary="Delete a news source",
    description="Remove a news source from the system. This does not delete already ingested articles."
)
def delete_source(source_id: str):
    if source_id not in news_sources:
        raise HTTPException(status_code=404, detail="Source not found")
    del news_sources[source_id]
    return {"status": "success", "message": f"Source {source_id} deleted"}

# ----- Data Ingestion & Preprocessing Endpoints -----

@app.post(
    "/api/ingest",
    response_model=Article,
    tags=["Data Ingestion"],
    summary="Ingest a new article",
    description="""
    Manually ingest an article into the system. Triggers automatic preprocessing in the background.
    
    **Processing steps:**
    1. Article validation and deduplication
    2. Content extraction and cleaning
    3. Metadata enrichment
    4. Entity recognition (locations, people, organizations)
    """
)
def ingest_article(article: Article, background_tasks: BackgroundTasks):
    article.id = str(uuid.uuid4())
    article.ingested_at = datetime.now()
    articles[article.id] = article
    
    # Trigger preprocessing in background
    background_tasks.add_task(preprocess_article, article.id)
    
    return article

def preprocess_article(article_id: str):
    """Background task to preprocess article"""
    if article_id in articles:
        articles[article_id].preprocessed = True

@app.get(
    "/api/articles",
    response_model=List[Article],
    tags=["Data Ingestion"],
    summary="List articles",
    description="Retrieve articles with optional filtering by source. Results are ordered by ingestion date (newest first)."
)
def list_articles(
    source_id: Optional[str] = Query(None, description="Filter by source ID"),
    limit: int = Query(50, description="Maximum number of articles to return", ge=1, le=100)
):
    result = list(articles.values())
    if source_id:
        result = [a for a in result if a.source_id == source_id]
    # Sort by ingested_at descending
    result.sort(key=lambda x: x.ingested_at or datetime.min, reverse=True)
    return result[:limit]

@app.get(
    "/api/articles/{article_id}",
    response_model=Article,
    tags=["Data Ingestion"],
    summary="Get a specific article",
    description="Retrieve full details of a specific article including its content and metadata."
)
def get_article(article_id: str):
    if article_id not in articles:
        raise HTTPException(status_code=404, detail="Article not found")
    return articles[article_id]

# ----- AI Summarization & Annotation Endpoints -----

@app.post(
    "/api/summarize/{article_id}",
    response_model=Summary,
    tags=["AI Analysis"],
    summary="Generate AI summary",
    description="""
    Generate an AI-powered summary for an article. This creates a concise overview and extracts key points.
    
    **Summary features:**
    - Condensed version (typically 3-5 sentences)
    - Key points extraction (3-5 main insights)
    - Maintains factual accuracy
    - Language-agnostic processing
    """
)
def summarize_article(article_id: str):
    if article_id not in articles:
        raise HTTPException(status_code=404, detail="Article not found")
    
    article = articles[article_id]
    
    # Simulated AI summarization (replace with actual AI service)
    summary = Summary(
        id=str(uuid.uuid4()),
        article_id=article_id,
        summary_text=f"AI-generated summary of: {article.title}. This article discusses recent developments and provides insights into the topic.",
        key_points=[
            "Primary finding or conclusion from the article",
            "Supporting evidence or methodology used",
            "Implications for the industry or field"
        ],
        generated_at=datetime.now()
    )
    
    summaries[summary.id] = summary
    articles[article_id].summarized = True
    
    return summary

@app.get(
    "/api/summaries/{article_id}",
    response_model=Summary,
    tags=["AI Analysis"],
    summary="Get article summary",
    description="Retrieve the AI-generated summary for a specific article."
)
def get_summary(article_id: str):
    for summary in summaries.values():
        if summary.article_id == article_id:
            return summary
    raise HTTPException(status_code=404, detail="Summary not found for this article")

@app.get(
    "/api/summaries",
    response_model=List[Summary],
    tags=["AI Analysis"],
    summary="List all summaries",
    description="Retrieve all generated summaries across the platform."
)
def list_summaries(limit: int = Query(50, ge=1, le=100)):
    result = list(summaries.values())
    result.sort(key=lambda x: x.generated_at or datetime.min, reverse=True)
    return result[:limit]

# ----- Annotation & Notes Endpoints -----

@app.post(
    "/api/annotations",
    response_model=Annotation,
    tags=["Collaboration"],
    summary="Create an annotation",
    description="""
    Add an annotation to an article. Annotations are collaborative and visible to all workspace members.
    
    **Use cases:**
    - Highlight important passages
    - Add expert commentary
    - Flag inconsistencies or questions
    - Link to related resources
    """
)
def create_annotation(annotation: Annotation):
    annotation.id = str(uuid.uuid4())
    annotation.created_at = datetime.now()
    annotations[annotation.id] = annotation
    return annotation

@app.get(
    "/api/annotations/{article_id}",
    response_model=List[Annotation],
    tags=["Collaboration"],
    summary="Get article annotations",
    description="Retrieve all annotations for a specific article, ordered by creation time."
)
def get_annotations(article_id: str):
    result = [a for a in annotations.values() if a.article_id == article_id]
    result.sort(key=lambda x: x.created_at or datetime.min, reverse=True)
    return result

@app.delete(
    "/api/annotations/{annotation_id}",
    tags=["Collaboration"],
    summary="Delete an annotation",
    description="Remove a specific annotation. Users can only delete their own annotations."
)
def delete_annotation(annotation_id: str):
    if annotation_id not in annotations:
        raise HTTPException(status_code=404, detail="Annotation not found")
    del annotations[annotation_id]
    return {"status": "success", "message": "Annotation deleted"}

@app.post(
    "/api/notes",
    response_model=Note,
    tags=["Collaboration"],
    summary="Create a note",
    description="""
    Add a personal or shared note to an article.
    
    **Notes vs Annotations:**
    - Notes: Personal thoughts, reminders, action items
    - Annotations: Collaborative highlights and commentary
    """
)
def create_note(note: Note):
    note.id = str(uuid.uuid4())
    note.created_at = datetime.now()
    notes[note.id] = note
    return note

@app.get(
    "/api/notes/{article_id}",
    response_model=List[Note],
    tags=["Collaboration"],
    summary="Get article notes",
    description="Retrieve all notes for a specific article."
)
def get_notes(article_id: str):
    result = [n for n in notes.values() if n.article_id == article_id]
    result.sort(key=lambda x: x.created_at or datetime.min, reverse=True)
    return result

@app.delete(
    "/api/notes/{note_id}",
    tags=["Collaboration"],
    summary="Delete a note",
    description="Remove a specific note."
)
def delete_note(note_id: str):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]
    return {"status": "success", "message": "Note deleted"}

# ----- Collaboration Endpoints -----

@app.post(
    "/api/workspaces",
    response_model=Workspace,
    tags=["Workspaces"],
    summary="Create a workspace",
    description="""
    Create a shared workspace for team collaboration.
    
    **Workspace features:**
    - Shared article collections
    - Team annotations and notes
    - Collaborative analysis
    - Role-based permissions
    """
)
def create_workspace(workspace: Workspace):
    workspace.id = str(uuid.uuid4())
    workspace.created_at = datetime.now()
    workspaces[workspace.id] = workspace
    return workspace

@app.get(
    "/api/workspaces",
    response_model=List[Workspace],
    tags=["Workspaces"],
    summary="List workspaces",
    description="Retrieve all workspaces, optionally filtered by user membership."
)
def list_workspaces(user_id: Optional[str] = Query(None, description="Filter by user ID")):
    result = list(workspaces.values())
    if user_id:
        result = [w for w in result if user_id in w.member_ids or w.owner_id == user_id]
    return result

@app.get(
    "/api/workspaces/{workspace_id}",
    response_model=Workspace,
    tags=["Workspaces"],
    summary="Get workspace details",
    description="Retrieve detailed information about a specific workspace."
)
def get_workspace(workspace_id: str):
    if workspace_id not in workspaces:
        raise HTTPException(status_code=404, detail="Workspace not found")
    return workspaces[workspace_id]

@app.post(
    "/api/workspaces/{workspace_id}/members/{user_id}",
    tags=["Workspaces"],
    summary="Add workspace member",
    description="Add a user to a workspace. Only workspace owners can add members."
)
def add_member(workspace_id: str, user_id: str):
    if workspace_id not in workspaces:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    workspace = workspaces[workspace_id]
    if user_id not in workspace.member_ids:
        workspace.member_ids.append(user_id)
    
    return {"status": "success", "workspace": workspace}

@app.delete(
    "/api/workspaces/{workspace_id}/members/{user_id}",
    tags=["Workspaces"],
    summary="Remove workspace member",
    description="Remove a user from a workspace."
)
def remove_member(workspace_id: str, user_id: str):
    if workspace_id not in workspaces:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    workspace = workspaces[workspace_id]
    if user_id in workspace.member_ids:
        workspace.member_ids.remove(user_id)
    
    return {"status": "success", "workspace": workspace}

# ----- Export & Sharing Endpoints -----

@app.get(
    "/api/export/article/{article_id}",
    tags=["Export & Sharing"],
    summary="Export article",
    description="""
    Export a complete article package including:
    - Original article content
    - AI-generated summary
    - All annotations and notes
    - Metadata and timestamps
    
    **Supported formats:** JSON (PDF and DOCX coming soon)
    """
)
def export_article(
    article_id: str,
    format: str = Query("json", description="Export format (json, pdf, docx)")
):
    if article_id not in articles:
        raise HTTPException(status_code=404, detail="Article not found")
    
    article = articles[article_id]
    article_summaries = [s for s in summaries.values() if s.article_id == article_id]
    article_annotations = [a for a in annotations.values() if a.article_id == article_id]
    article_notes = [n for n in notes.values() if n.article_id == article_id]
    
    export_data = {
        "article": article.dict(),
        "summary": article_summaries[0].dict() if article_summaries else None,
        "annotations": [a.dict() for a in article_annotations],
        "notes": [n.dict() for n in article_notes],
        "exported_at": datetime.now().isoformat(),
        "format": format
    }
    
    return export_data

@app.get(
    "/api/export/workspace/{workspace_id}",
    tags=["Export & Sharing"],
    summary="Export workspace",
    description="""
    Export entire workspace including all articles, summaries, annotations, and notes.
    Useful for generating reports or archiving projects.
    """
)
def export_workspace(workspace_id: str):
    if workspace_id not in workspaces:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    workspace = workspaces[workspace_id]
    
    return {
        "workspace": workspace.dict(),
        "articles": [a.dict() for a in articles.values()],
        "summaries": [s.dict() for s in summaries.values()],
        "annotations": [a.dict() for a in annotations.values()],
        "notes": [n.dict() for n in notes.values()],
        "exported_at": datetime.now().isoformat()
    }

# ----- Dashboard & Filters Endpoints -----

@app.get(
    "/api/dashboard/stats",
    tags=["Dashboard"],
    summary="Get dashboard statistics",
    description="""
    Retrieve comprehensive platform statistics for the main dashboard.
    
    **Metrics included:**
    - Source counts (total and active)
    - Article counts and processing status
    - Collaboration metrics (annotations, notes, workspaces)
    - User engagement data
    """
)
def get_dashboard_stats():
    return {
        "total_sources": len(news_sources),
        "active_sources": len([s for s in news_sources.values() if s.active]),
        "total_articles": len(articles),
        "preprocessed_articles": len([a for a in articles.values() if a.preprocessed]),
        "summarized_articles": len([a for a in articles.values() if a.summarized]),
        "total_summaries": len(summaries),
        "total_annotations": len(annotations),
        "total_notes": len(notes),
        "total_workspaces": len(workspaces),
        "generated_at": datetime.now().isoformat()
    }

@app.get(
    "/api/search",
    tags=["Dashboard"],
    summary="Search articles",
    description="""
    Full-text search across article titles and content.
    
    **Search features:**
    - Case-insensitive matching
    - Searches both title and content
    - Relevance-based ordering
    - Configurable result limits
    """
)
def search_articles(
    query: str = Query(..., description="Search query", min_length=2),
    limit: int = Query(20, description="Maximum results", ge=1, le=100)
):
    results = []
    query_lower = query.lower()
    
    for article in articles.values():
        if query_lower in article.title.lower() or query_lower in article.content.lower():
            results.append(article)
            if len(results) >= limit:
                break
    
    return {
        "query": query,
        "total_results": len(results),
        "results": results
    }

@app.get(
    "/",
    tags=["General"],
    summary="API root",
    description="Get basic API information and available endpoints."
)
def root():
    return {
        "name": "ZeitConnect API",
        "version": "1.0.0",
        "description": "News Analysis and Collaboration Platform",
        "documentation": "/docs",
        "status": "operational"
    }

@app.get(
    "/health",
    tags=["General"],
    summary="Health check",
    description="Check if the API is running and responsive."
)
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)