from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class RentPayments(BaseModel):
    tenant_id: int
    amount: Any
    payment_date: Optional[Any]=None
    payment_status: Optional[Any]=None


class ReadRentPayments(BaseModel):
    tenant_id: int
    amount: Any
    payment_date: Optional[Any]=None
    payment_status: Optional[Any]=None
    class Config:
        from_attributes = True


class Tenants(BaseModel):
    name: str
    phone: Optional[str]=None
    address: Optional[str]=None
    room_id: Optional[Union[int, float]]=None
    join_date: Optional[Any]=None


class ReadTenants(BaseModel):
    name: str
    phone: Optional[str]=None
    address: Optional[str]=None
    room_id: Optional[Union[int, float]]=None
    join_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Rooms(BaseModel):
    room_number: str
    room_type: Optional[str]=None
    rent_amount: Any
    status: Optional[Any]=None


class ReadRooms(BaseModel):
    room_number: str
    room_type: Optional[str]=None
    rent_amount: Any
    status: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRentPayments(BaseModel):
    tenant_id: Any = Field(...)
    amount: str = Field(..., max_length=100)
    payment_date: Optional[str]=None
    payment_status: Optional[str]=None

    class Config:
        from_attributes = True



class PutRoomsRoomId(BaseModel):
    room_id: Any = Field(...)
    room_number: str = Field(..., max_length=20)
    room_type: Optional[str]=None
    rent_amount: str = Field(..., max_length=100)
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostRooms(BaseModel):
    room_number: str = Field(..., max_length=20)
    room_type: Optional[str]=None
    rent_amount: str = Field(..., max_length=100)
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostTenants(BaseModel):
    name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    address: Optional[str]=None
    room_id: Optional[Any]=None
    join_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutRentPaymentsPaymentId(BaseModel):
    payment_id: Any = Field(...)
    tenant_id: Any = Field(...)
    amount: str = Field(..., max_length=100)
    payment_date: Optional[str]=None
    payment_status: Optional[str]=None

    class Config:
        from_attributes = True



class PutTenantsTenantId(BaseModel):
    tenant_id: int = Field(...)
    name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    address: Optional[str]=None
    room_id: Optional[int]=None
    join_date: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteRoomsRoomIdQueryParams(BaseModel):
    """Query parameter validation for delete_rooms_room_id"""
    room_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetRentPaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for get_rent_payments_payment_id"""
    payment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRentPaymentsPaymentIdQueryParams(BaseModel):
    """Query parameter validation for delete_rent_payments_payment_id"""
    payment_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetRoomsRoomIdQueryParams(BaseModel):
    """Query parameter validation for get_rooms_room_id"""
    room_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetTenantsTenantIdQueryParams(BaseModel):
    """Query parameter validation for get_tenants_tenant_id"""
    tenant_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTenantsTenantIdQueryParams(BaseModel):
    """Query parameter validation for delete_tenants_tenant_id"""
    tenant_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
