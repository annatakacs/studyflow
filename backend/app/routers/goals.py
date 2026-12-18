from fastapi import APIRouter

router = APIRouter()


@router.get("/goals/today")
async def get_goals():
    return [{"goals"}]

@router.put("/goals/today")
async def put_goals():
    return [{"Got": "today"}]