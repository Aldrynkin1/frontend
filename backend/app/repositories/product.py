from ..models.product import Product
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..schemas.product import ProductCreate, ProductResponce

class ProductRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_product_by_name(self, name: str) -> Product | None:
        get_product = select(Product).where(Product.name == name)
        product = await self.db.execute(get_product)
        return product.scalar_one_or_none()

    async def get_product_by_id(self, id: int) -> Product | None:
        get_product = select(Product).where(Product.id == id)
        product = await self.db.execute(get_product)
        return product.scalar_one_or_none()

    async def get_list_products_by_category(self, category: str) -> list[Product] | None | Exception:
        get_products = select(Product).where(Product.category == category)
        products = await self.db.execute(get_products)
        try:
            return products.scalars().all()
        except Exception as e:
            raise e

    async def get_all_products(self) -> list[Product]:
        get_products = select(Product)
        products = await self.db.execute(get_products)
        try:
            return products.scalars().all()
        except Exception as e:
            raise e

    async def create_product(self, product_data: ProductCreate) -> Product:
        new_product = Product(**product_data.model_dump())
        try:
            self.db.add(new_product)
            await self.db.commit()
            await self.db.refresh(new_product)
        except Exception:
            await self.db.rollback()
            raise
        return new_product

    async def update_product(self, product_id: int, \
                              id: int, price: float, name: str, category_id: int, \
                                description: str | None = None , image: str | None = None
                                ) -> None:
        get_product = select(Product).where(Product.id == product_id)
        product = await self.db.execute(get_product)

        new_product = product.scalar_one_or_none()
        if new_product is not None:
            new_product.id = id
            new_product.price = price
            new_product.name = name
            new_product.category_id = category_id
            new_product.description = description if description is not None else None
            new_product.image = image if image is not None else None

        try:
            self.db.delete(product)
            self.db.add(new_product)
        except Exception as e:
            raise e

    async def delete_product_by_id(self, product_id: int) -> str:
        query = select(Product).where(Product.id == product_id)
        result = await self.db.execute(query)
        product = result.scalar_one_or_none()

        if product is None:
            return 'Product not found'

        product_name = product.name  # сохраняем имя до удаления
        try:
            await self.db.delete(product)
            await self.db.commit()
            return f'Product {product_name} has been deleted'
        except Exception as e:
            await self.db.rollback()
            raise e

