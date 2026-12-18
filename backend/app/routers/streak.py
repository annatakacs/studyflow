from fastapi import APIRouter

router = APIRouter()


@router.get("/streak")
async def get_streak():
    return [{"streak"}]

