from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..core.database import get_db
from ..services.product import ProductService
from ..schemas.product import ProductCreate

router = APIRouter(
    prefix='/product',
    tags=['products']
)

@router.get('/all', status_code=status.HTTP_200_OK)
async def get_all_products(db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    products = await service.get_all_products()

    return products

@router.get('/product/{id}', status_code=status.HTTP_200_OK)
async def get_product_by_id(id: int, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    product = await service.get_product_by_id(id)

    return product

@router.post('/create', status_code=status.HTTP_200_OK)
async def create_product(product_data: ProductCreate, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    product = await service.create_product(product_data)

    return product

@router.post('/update/{id}', status_code=status.HTTP_200_OK)
async def update_product_by_id(id: int, product_data: ProductCreate, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    product = await service.update_product(id, product_data)
    
    return product

@router.delete('/delete/{id}', status_code=status.HTTP_200_OK)
async def delete_product_by_id(id: int, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    product = await service.delete_product(id)

    return product

@router.get('/{name}', status_code=status.HTTP_200_OK)
async def get_product_by_name(name: str, db: AsyncSession = Depends(get_db)):
    service = ProductService(db)
    product = await service.get_product_by_name(name)

    return product