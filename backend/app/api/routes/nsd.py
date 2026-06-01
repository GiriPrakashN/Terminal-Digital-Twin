from html import parser

from fastapi import APIRouter
from fastapi import File
from fastapi import UploadFile
from app.parsers.nsd_parser import NSDParser
from app.database.session import SessionLocal
from app.services.vessel_creation_service import (
    VesselCreationService,
)

router = APIRouter()


@router.post(
    "/upload",
)
async def upload_nsd_file(
    file: UploadFile = File(...),
):
    """
    Upload and validate NSD vessel file.
    """

    parser = NSDParser()

    temporary_file_path = (
        f"backend/temp_{file.filename}"
    )

    with open(
        temporary_file_path,
        "wb",
    ) as temporary_file:

        temporary_file.write(
            await file.read()
        )

    parser.validate_nsd_file(
        temporary_file_path,
    )

    inspection_result = (
    parser.inspect_raw_file_content(
        temporary_file_path,
    )
)

    token_result = (
    parser.extract_readable_tokens(
        temporary_file_path,
    )
)

    segment_result = (
    parser.analyze_binary_segments(
        temporary_file_path,
    )
)

    bay_result = (
        parser.decode_bay_structure(
            temporary_file_path,
    )
)

    return {
        "message": "NSD file inspected successfully.",
        "file_name": file.filename,
        "inspection_result": inspection_result,
        "token_result": token_result,
        "segment_result": segment_result,
        "bay_result": bay_result,
}
    
    
@router.post(
    "/create-vessel",
)
async def create_vessel_from_nsd(
    file: UploadFile = File(...),
):
    """
    Create persistent vessel topology from NSD.
    """

    temporary_file_path = (
        f"backend/temp_{file.filename}"
    )

    with open(
        temporary_file_path,
        "wb",
    ) as temporary_file:

        temporary_file.write(
            await file.read()
        )

    db = SessionLocal()

    try:

        creation_service = (
            VesselCreationService()
        )

        creation_result = (
            creation_service
            .create_vessel_from_nsd(
                db=db,
                nsd_file_path=temporary_file_path,
            )
        )

        return {
            "message": (
                "Vessel created successfully."
            ),
            "creation_result": creation_result,
        }

    finally:

        db.close()