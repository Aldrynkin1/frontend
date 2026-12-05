from ..models.category import Category
from ..models.product import Product
from ..schemas.product import ProductResponce
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..schemas.category import CategoryCreate, CategoryResponse

class CategoryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_categories(self) -> list[CategoryResponse]:
        get_categories = select(Category)
        result = await self.db.execute(get_categories)
        return [CategoryResponse.model_validate(category) for category in result.scalars().all()]

    async def get_category_by_id(self, id: int) -> CategoryResponse | None:
        get_category = select(Category).where(Category.id == id)
        category = await self.db.execute(get_category)
        try:
            return CategoryResponse.model_validate(category.scalar_one_or_none())
        except Exception as e:
            print(f'\n\n\nget_category_by_id error, {e}')
            return None

    async def get_category_by_name(self, name: str) -> CategoryResponse | Exception:
        get_category = select(Category).where(Category.name == name)
        category = await self.db.execute(get_category)
        try:
            return CategoryResponse.model_validate(category.scalar_one_or_none())
        except Exception as e:
            return e

    async def get_category_items_by_id(self, id: int) -> list[ProductResponce] | None:
        category_query = select(Category.id).where(Category.id == id)
        category_result = await self.db.execute(category_query)
        
        if category_result.scalar_one_or_none() is None:
            return None

        products_query = select(Product).where(Product.category_id == id)
        products_result = await self.db.execute(products_query)
        
        return [ProductResponce.model_validate(p, from_attributes=True) for p in products_result.scalars().all()]

    async def create_category(self, category_data: CategoryCreate) -> Category:
        if not category_data or not category_data.name:
            raise ValueError("Category name cannot be empty.")

        new_category = Category(**category_data.model_dump())
        await self.db.add(new_category)  

        try:
            await self.db.commit()
            await self.db.refresh(new_category)
            return new_category
        except Exception as e:
            await self.db.rollback()
            raise RuntimeError(f"Database error while creating category: {e}") from e


    async def update_category(self, id: int, new_category_name: str) -> CategoryResponse:
        get_category = select(Category).where(Category.id == id)
        result = await self.db.execute(get_category)
        category = result.scalar_one_or_none()
        
        if category is not None:
            category.name = new_category_name
            await self.db.commit()
            await self.db.refresh(category)
            return CategoryResponse.model_validate(category)
        else:
            category_data = CategoryCreate(name=new_category_name)
            new_category = await self.create_category(category_data)
            return CategoryResponse.model_validate(new_category)




    async def delete_category(self, category_id: int) -> str:
        get_category = select(Category).where(Category.id == category_id)
        result = await self.db.execute(get_category)
        category = result.scalar_one_or_none()
        
        if not category:
            raise ValueError(f"Category with id {category_id} not found")
            
        await self.db.delete(category)
        await self.db.commit()
        return f"Category: {category.name} has been deleted"
