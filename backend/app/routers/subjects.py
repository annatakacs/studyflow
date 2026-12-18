from fastapi import APIRouter

router = APIRouter()


@router.get("/subjects/")
async def get_subjects(subject_id: str):
    return [{"Subjects"}]

@router.post("/subjects/")
def post_subjects(subject_id: str):
    return 0

@router.delete("/subjects/{subject_id}")
async def delete_subjects(subject_id: str):
    return [{"Deleted": subject_id}]

