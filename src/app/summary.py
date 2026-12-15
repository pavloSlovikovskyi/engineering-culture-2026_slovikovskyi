"""Текстове зведення записів для внутрішньої розсилки."""

import os
import secrets

from fastapi import APIRouter, Header, HTTPException
from fastapi.responses import PlainTextResponse
from jinja2 import Template

from app.storage import storage

TEMPLATE = Template(
    "Записів: {{ items | length }}\n"
    "{% for item in items %}"
    "#{{ item.id }} [{{ item.status.value }}] {{ item.title }}\n"
    "{% endfor %}"
)

router = APIRouter()


@router.get("/summary", response_class=PlainTextResponse)
def summary(x_internal_key: str = Header(default="")) -> str:
    """Повертає зведення клієнту з налаштованим ключем."""
    expected = os.getenv("INTERNAL_API_KEY", "").strip()
    if not expected:
        raise HTTPException(status_code=503, detail="INTERNAL_API_KEY не задано")
    if not secrets.compare_digest(x_internal_key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Потрібен внутрішній ключ")
    return TEMPLATE.render(items=storage.list_all())
