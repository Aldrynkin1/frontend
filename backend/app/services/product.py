from ..repositories.product import ProductRepository
from ..models.product import Product
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from ..schemas.product import ProductResponce, ProductCreate
from sqlalchemy import select

class ProductService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.product_repo = ProductRepository(db)

    async def get_product_by_id(self, id: int) -> ProductResponce:
        product = await self.product_repo.get_product_by_id(id)

        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

        return ProductResponce.model_validate(product)

    async def get_product_by_name(self, name: str) -> ProductResponce:
        product = await self.product_repo.get_product_by_name(name)

        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='The product not found')

        return ProductResponce.model_validate(product)

    async def get_all_products(self) -> list[ProductResponce]:
        products = await self.product_repo.get_all_products()
        if products is not None:
            return [ProductResponce.model_validate(p) for p in products]
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Products not found')


    async def create_product(self, product_data: ProductCreate) -> Product | None:
        existing_product = await self.product_repo.get_product_by_name(product_data.name)
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail='The product already exists',
            )

        product = await self.product_repo.create_product(product_data)
        return product

    async def update_product(
            self, id: int, product_data: ProductCreate
        ) -> ProductResponce:
        query = select(Product).where(Product.id == id)
        result = await self.db.execute(query)
        product = result.scalar_one_or_none()

        if product is not None:
            for key, value in product_data.model_dump(exclude_unset=True).items():
                setattr(product, key, value)

            await self.db.commit()
            await self.db.refresh(product)
        else:
            product = await self.product_repo.create_product(product_data)

        return ProductResponce.model_validate(product, from_attributes=True)


    async def delete_product(self, id: int) -> ProductResponce:
        query = select(Product).where(Product.id == id)
        result = await self.db.execute(query)
        product = result.scalar_one_or_none()

        if product is not None:
            response = ProductResponce.model_validate(product, from_attributes=True)
            await self.product_repo.delete_product_by_id(id)
            return response
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail='Product not found'
            )

