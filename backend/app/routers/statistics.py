from fastapi import APIRouter

router = APIRouter()


@router.get("/statistics/weekly")
async def get_weekly_statistics():
    return [{"statistics"}]

@router.get("/statistics/subjects")
async def get_subjects_statistics():
    return 0


