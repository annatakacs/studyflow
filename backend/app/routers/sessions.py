from fastapi import APIRouter

router = APIRouter()


@router.get("/sessions/")
async def get_sessions():
    return [{"sessions"}]

@router.post("/sessions/")
def post_sessions():
    return 0

@router.get("/sessions/today")
async def delete_sessions():
    return [{"Got": "today"}]

