from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..core.database import get_db
from ..schemas.category import CategoryCreate
from ..services.category import CategoryService

router = APIRouter(
    prefix='/category',
    tags=['categoryes']
)

@router.get('/all', status_code=status.HTTP_200_OK)
async def get_all_categories(db: AsyncSession = Depends(get_db)):
    service = CategoryService(db)

    all_cat = await service.get_all_categories()

    return all_cat if all_cat is not None else None

@router.get('/{id}/products', status_code=status.HTTP_200_OK)
async def get_all_products_by_category(id: int, db: AsyncSession = Depends(get_db)):
    service = CategoryService(db)
    all_products = await service.get_products_by_category_id(id)

    return all_products

@router.post('/create_category', status_code=status.HTTP_200_OK)
async def create_category(category_data: CategoryCreate, db: AsyncSession = Depends(get_db)):
    service = CategoryService(db)
    category = await service.create_category(category_data)

    return category


@router.get('/{id}', status_code=status.HTTP_200_OK)
async def get_category_by_id(id: int, db: AsyncSession = Depends(get_db)):
    serv = CategoryService(db)
    category = await serv.get_category_by_id(id)
    return category 

@router.delete('/{id}/delete', status_code=status.HTTP_200_OK)
async def delete_category_by_id(id: int, db: AsyncSession = Depends(get_db)):
    serv = CategoryService(db)
    category_for_delete = await serv.delete_category(id)

    return category_for_delete

@router.post('/update/{id}', status_code=status.HTTP_200_OK)
async def update_category_by_id(id: int, new_name: str, db: AsyncSession = Depends(get_db)):
    serv = CategoryService(db)
    category = await serv.update_category(id, new_name)

    return category

@router.get('/{name}', status_code=status.HTTP_200_OK)
async def get_category_by_name(name: str, db: AsyncSession = Depends(get_db)):
    serv = CategoryService(db)
    category = await serv.get_category_by_name(name)

    return category