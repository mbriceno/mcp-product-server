from src.repositories.category_repo import CategoryRepository
from sqlalchemy.ext.asyncio import AsyncSession

class CategoryService:
    def __init__(self, session: AsyncSession):
        self.repo = CategoryRepository(session)

    async def get_all(self):
        return await self.repo.get_all()
