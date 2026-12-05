from ..repositories.category import CategoryRepository
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from ..schemas.category import CategoryCreate, CategoryResponse
from ..schemas.product import ProductResponce

class CategoryService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.category_repository = CategoryRepository(db)

    async def get_all_categories(self) -> list[CategoryResponse]:
        return await self.category_repository.get_all_categories()

    async def create_category(self, category_data: CategoryCreate) -> CategoryResponse:
        try:
            category = await self.category_repository.create_category(category_data)
            return CategoryResponse.model_validate(category)

        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f'Error: {e}')

    async def get_category_by_id(self, category_id: int) -> CategoryResponse | None:

        try: 
            category = await self.category_repository.get_category_by_id(category_id)
            return CategoryResponse.model_validate(category)

        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Error {e}')

    async def get_category_by_name(self, category_name: str) -> CategoryResponse:
        try:
            category = await self.category_repository.get_category_by_name(category_name)
            return CategoryResponse.model_validate(category)
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Error {e}')

    async def update_category(self, id: int, name: str) -> CategoryResponse:
        try:
            category = await self.category_repository.update_category(id, name)
            return CategoryResponse.model_validate(category)
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Error {e}')


    async def delete_category(self, category_id: int) -> dict:
        try:
            message = await self.category_repository.delete_category(category_id=category_id)
            return {"message": message}
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Error {e}")

    async def get_products_by_category_id(self, category_id: int) -> list[ProductResponce] | None:
        try:
            products = await self.category_repository.get_category_items_by_id(category_id)
            return [ProductResponce.model_validate(p, from_attributes=True) for p in products]
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Error {e}')

        