import io
import json
import tempfile
import zipfile
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from yoink.core.packer import PackOptions, pack_codebase, sanitize_text
from yoink.core.scanner import get_files_to_process
from yoink.core.tokenizer import count_tokens

router = APIRouter(prefix="/api/v1")


class FileInput(BaseModel):
    path: str
    content: str


class PackRequest(BaseModel):
    files: list[FileInput]
    strip_comments: bool | None = True
    strip_whitespace: bool | None = True
    mask_secrets: bool | None = True
    custom_secrets: dict[str, str] | None = None
    compliance_patterns: dict[str, str] | None = None
    visualize: bool | None = True


class PackResponse(BaseModel):
    total_files: int
    packed_content: str
    estimated_tokens: int


class SanitizeRequest(BaseModel):
    content: str
    file_extension: str = ".py"
    strip_comments: bool = True
    strip_whitespace: bool = True
    mask_secrets: bool = True
    custom_secrets: dict[str, str] | None = None
    compliance_patterns: dict[str, str] | None = None


class SanitizeResponse(BaseModel):
    sanitized_content: str
    estimated_tokens: int


@router.post("/sanitize", response_model=SanitizeResponse)
async def sanitize_content(request: SanitizeRequest):
    """Sanitize a single file payload by stripping comments/whitespace and masking secrets."""
    sanitized = sanitize_text(
        request.content, request.file_extension,
        strip_comments=request.strip_comments, strip_whitespace=request.strip_whitespace,
        mask_sensitive=request.mask_secrets, custom_secrets=request.custom_secrets,
        compliance_patterns=request.compliance_patterns,
    )
    return SanitizeResponse(sanitized_content=sanitized, estimated_tokens=count_tokens(sanitized))


@router.post("/pack", response_model=PackResponse)
async def pack_files(request: PackRequest):
    """Pack an in-memory list of file paths and contents into a single Markdown payload."""
    if not request.files:
        raise HTTPException(status_code=400, detail="No files provided.")

    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        file_paths: list[Path] = []
        for file_input in request.files:
            target_file = temp_path / file_input.path
            target_file.parent.mkdir(parents=True, exist_ok=True)
            target_file.write_text(file_input.content, encoding="utf-8")
            file_paths.append(target_file)

        packed_md = pack_codebase(
            root_dir=temp_path,
            files=file_paths,
            options=PackOptions(
                strip_comments=bool(request.strip_comments),
                strip_whitespace=bool(request.strip_whitespace),
                mask_sensitive=bool(request.mask_secrets),
                custom_secrets=request.custom_secrets,
                compliance_patterns=request.compliance_patterns,
                visualize=bool(request.visualize),
            ),
        )
        return PackResponse(total_files=len(file_paths), packed_content=packed_md, estimated_tokens=count_tokens(packed_md))


@router.post("/pack-zip", response_model=PackResponse)
async def pack_zip(
    zip_file: Annotated[UploadFile, File()],
    strip_comments: Annotated[bool, Form()] = True,
    strip_whitespace: Annotated[bool, Form()] = True,
    mask_secrets: Annotated[bool, Form()] = True,
    visualize: Annotated[bool, Form()] = True,
):
    """Extract an uploaded ZIP codebase, apply any embedded .yoinkconfig.json, and pack it."""
    if not zip_file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Uploaded file must be a zip archive.")

    contents = await zip_file.read()
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        try:
            with zipfile.ZipFile(io.BytesIO(contents)) as archive:
                archive.extractall(temp_path)
        except (zipfile.BadZipFile, OSError) as exc:
            raise HTTPException(status_code=400, detail=f"Invalid zip file: {exc}") from exc

        archive_config: dict = {}
        config_file = temp_path / ".yoinkconfig.json"
        if config_file.exists():
            try:
                archive_config = json.loads(config_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                pass

        files = get_files_to_process(
            temp_path, archive_config.get("exclude_patterns"), archive_config.get("include_extensions")
        )
        if not files:
            raise HTTPException(status_code=400, detail="No valid text files found in the zip archive.")

        packed_md = pack_codebase(
            root_dir=temp_path,
            files=files,
            options=PackOptions(
                strip_comments=strip_comments,
                strip_whitespace=strip_whitespace,
                mask_sensitive=mask_secrets,
                custom_secrets=archive_config.get("secret_patterns"),
                compliance_patterns=archive_config.get("compliance_patterns"),
                visualize=visualize,
            ),
        )
        return PackResponse(total_files=len(files), packed_content=packed_md, estimated_tokens=count_tokens(packed_md))
