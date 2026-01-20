from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import default_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/rent_payments/')
async def get_rent_payments(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_rent_payments(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/rent_payments/')
async def post_rent_payments(request: Request, raw_data: schemas.PostRentPayments, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_rent_payments(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/rooms/')
async def get_rooms(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_rooms(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/rooms/room_id/')
async def put_rooms_room_id(request: Request, raw_data: schemas.PutRoomsRoomId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_rooms_room_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/rooms/room_id/')
async def delete_rooms_room_id(request: Request, query: schemas.DeleteRoomsRoomIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_rooms_room_id(request, db, query.room_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/rent_payments/payment_id/')
async def get_rent_payments_payment_id(request: Request, query: schemas.GetRentPaymentsPaymentIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_rent_payments_payment_id(request, db, query.payment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/rent_payments/payment_id/')
async def delete_rent_payments_payment_id(request: Request, query: schemas.DeleteRentPaymentsPaymentIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_rent_payments_payment_id(request, db, query.payment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/rooms/room_id/')
async def get_rooms_room_id(request: Request, query: schemas.GetRoomsRoomIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_rooms_room_id(request, db, query.room_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/rooms/')
async def post_rooms(request: Request, raw_data: schemas.PostRooms, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_rooms(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tenants/')
async def post_tenants(request: Request, raw_data: schemas.PostTenants, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_tenants(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/rent_payments/payment_id/')
async def put_rent_payments_payment_id(request: Request, raw_data: schemas.PutRentPaymentsPaymentId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_rent_payments_payment_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tenants/tenant_id/')
async def get_tenants_tenant_id(request: Request, query: schemas.GetTenantsTenantIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_tenants_tenant_id(request, db, query.tenant_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tenants/')
async def get_tenants(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_tenants(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tenants/tenant_id/')
async def put_tenants_tenant_id(request: Request, raw_data: schemas.PutTenantsTenantId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_tenants_tenant_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tenants/tenant_id/')
async def delete_tenants_tenant_id(request: Request, query: schemas.DeleteTenantsTenantIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_tenants_tenant_id(request, db, query.tenant_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

