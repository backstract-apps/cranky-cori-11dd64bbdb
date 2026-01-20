from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_rent_payments(request: Request, db: Session):

    query = db.query(models.RentPayments)

    rent_payments_all = query.all()
    rent_payments_all = (
        [new_data.to_dict() for new_data in rent_payments_all]
        if rent_payments_all
        else rent_payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rent_payments_all": rent_payments_all},
    }
    return res


async def post_rent_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostRentPayments,
):
    tenant_id: Union[int, float] = raw_data.tenant_id
    amount: str = raw_data.amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_status: str = raw_data.payment_status

    record_to_be_added = {
        "amount": amount,
        "tenant_id": tenant_id,
        "payment_date": payment_date,
        "payment_status": payment_status,
    }
    new_rent_payments = models.RentPayments(**record_to_be_added)
    db.add(new_rent_payments)
    db.commit()
    db.refresh(new_rent_payments)
    rent_payments_inserted_record = new_rent_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rent_payments_inserted_record": rent_payments_inserted_record},
    }
    return res


async def get_rooms(request: Request, db: Session):

    query = db.query(models.Rooms)

    rooms_all = query.all()
    rooms_all = (
        [new_data.to_dict() for new_data in rooms_all] if rooms_all else rooms_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_all": rooms_all},
    }
    return res


async def put_rooms_room_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRoomsRoomId,
):
    room_id: Union[int, float] = raw_data.room_id
    room_number: str = raw_data.room_number
    room_type: str = raw_data.room_type
    rent_amount: str = raw_data.rent_amount
    status: str = raw_data.status

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.room_id == room_id))
    rooms_edited_record = query.first()

    if rooms_edited_record:
        for key, value in {
            "status": status,
            "room_id": room_id,
            "room_type": room_type,
            "rent_amount": rent_amount,
            "room_number": room_number,
        }.items():
            setattr(rooms_edited_record, key, value)

        db.commit()

        db.refresh(rooms_edited_record)

        rooms_edited_record = (
            rooms_edited_record.to_dict()
            if hasattr(rooms_edited_record, "to_dict")
            else vars(rooms_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_edited_record": rooms_edited_record},
    }
    return res


async def delete_rooms_room_id(
    request: Request, db: Session, room_id: Union[int, float]
):

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.room_id == room_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rooms_deleted = record_to_delete.to_dict()
    else:
        rooms_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_deleted": rooms_deleted},
    }
    return res


async def get_rent_payments_payment_id(
    request: Request, db: Session, payment_id: Union[int, float]
):

    query = db.query(models.RentPayments)
    query = query.filter(and_(models.RentPayments.payment_id == payment_id))

    rent_payments_one = query.first()

    rent_payments_one = (
        (
            rent_payments_one.to_dict()
            if hasattr(rent_payments_one, "to_dict")
            else vars(rent_payments_one)
        )
        if rent_payments_one
        else rent_payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rent_payments_one": rent_payments_one},
    }
    return res


async def delete_rent_payments_payment_id(
    request: Request, db: Session, payment_id: Union[int, float]
):

    query = db.query(models.RentPayments)
    query = query.filter(and_(models.RentPayments.payment_id == payment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rent_payments_deleted = record_to_delete.to_dict()
    else:
        rent_payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rent_payments_deleted": rent_payments_deleted},
    }
    return res


async def get_rooms_room_id(request: Request, db: Session, room_id: Union[int, float]):

    query = db.query(models.Rooms)
    query = query.filter(and_(models.Rooms.room_id == room_id))

    rooms_one = query.first()

    rooms_one = (
        (rooms_one.to_dict() if hasattr(rooms_one, "to_dict") else vars(rooms_one))
        if rooms_one
        else rooms_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_one": rooms_one},
    }
    return res


async def post_rooms(
    request: Request,
    db: Session,
    raw_data: schemas.PostRooms,
):
    room_number: str = raw_data.room_number
    room_type: str = raw_data.room_type
    rent_amount: str = raw_data.rent_amount
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "room_type": room_type,
        "rent_amount": rent_amount,
        "room_number": room_number,
    }
    new_rooms = models.Rooms(**record_to_be_added)
    db.add(new_rooms)
    db.commit()
    db.refresh(new_rooms)
    rooms_inserted_record = new_rooms.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rooms_inserted_record": rooms_inserted_record},
    }
    return res


async def post_tenants(
    request: Request,
    db: Session,
    raw_data: schemas.PostTenants,
):
    name: str = raw_data.name

    header_authorization: str = request.headers.get("header-authorization")
    phone: str = raw_data.phone

    header_authorization: str = request.headers.get("header-authorization")
    address: str = raw_data.address

    header_authorization: str = request.headers.get("header-authorization")
    room_id: Union[int, float] = raw_data.room_id

    header_authorization: str = request.headers.get("header-authorization")
    join_date: str = convert_to_datetime(raw_data.join_date)

    header_authorization: str = request.headers.get("header-authorization")

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "address": address,
        "room_id": room_id,
        "join_date": join_date,
    }
    new_tenants = models.Tenants(**record_to_be_added)
    db.add(new_tenants)
    db.commit()
    db.refresh(new_tenants)
    tenants_inserted_record = new_tenants.to_dict()

    import datetime
    import jwt

    secret_key = """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"""
    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": tenants_inserted_record,
    }

    jwt_secret_keys = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "jwt_secret_keys": jwt_secret_keys,
            "tenants_inserted_record": tenants_inserted_record,
        },
    }
    return res


async def put_rent_payments_payment_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRentPaymentsPaymentId,
):
    payment_id: Union[int, float] = raw_data.payment_id
    tenant_id: Union[int, float] = raw_data.tenant_id
    amount: str = raw_data.amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_status: str = raw_data.payment_status

    query = db.query(models.RentPayments)
    query = query.filter(and_(models.RentPayments.payment_id == payment_id))
    rent_payments_edited_record = query.first()

    if rent_payments_edited_record:
        for key, value in {
            "amount": amount,
            "tenant_id": tenant_id,
            "payment_id": payment_id,
            "payment_date": payment_date,
            "payment_status": payment_status,
        }.items():
            setattr(rent_payments_edited_record, key, value)

        db.commit()

        db.refresh(rent_payments_edited_record)

        rent_payments_edited_record = (
            rent_payments_edited_record.to_dict()
            if hasattr(rent_payments_edited_record, "to_dict")
            else vars(rent_payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rent_payments_edited_record": rent_payments_edited_record},
    }
    return res


async def get_tenants_tenant_id(
    request: Request, db: Session, tenant_id: Union[int, float]
):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Tenants)
    query = query.filter(and_(models.Tenants.tenant_id == tenant_id))

    tenants_one = query.first()

    tenants_one = (
        (
            tenants_one.to_dict()
            if hasattr(tenants_one, "to_dict")
            else vars(tenants_one)
        )
        if tenants_one
        else tenants_one
    )

    import jwt

    try:
        decode_jwt = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"decode_jwt": decode_jwt, "tenants_one": tenants_one},
    }
    return res


async def get_tenants(request: Request, db: Session):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Tenants)

    tenants_all = query.all()
    tenants_all = (
        [new_data.to_dict() for new_data in tenants_all] if tenants_all else tenants_all
    )

    import jwt

    try:
        decode_jwt = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"decode_jwt": decode_jwt, "tenants_all": tenants_all},
    }
    return res


async def put_tenants_tenant_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTenantsTenantId,
):
    tenant_id: Union[int, float] = raw_data.tenant_id

    header_authorization: str = request.headers.get("header-authorization")
    name: str = raw_data.name

    header_authorization: str = request.headers.get("header-authorization")
    phone: str = raw_data.phone

    header_authorization: str = request.headers.get("header-authorization")
    address: str = raw_data.address

    header_authorization: str = request.headers.get("header-authorization")
    room_id: Union[int, float] = raw_data.room_id

    header_authorization: str = request.headers.get("header-authorization")
    join_date: str = convert_to_datetime(raw_data.join_date)

    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Tenants)
    query = query.filter(and_(models.Tenants.tenant_id == tenant_id))
    tenants_edited_record = query.first()

    if tenants_edited_record:
        for key, value in {
            "name": name,
            "phone": phone,
            "address": address,
            "room_id": room_id,
            "join_date": join_date,
            "tenant_id": tenant_id,
        }.items():
            setattr(tenants_edited_record, key, value)

        db.commit()

        db.refresh(tenants_edited_record)

        tenants_edited_record = (
            tenants_edited_record.to_dict()
            if hasattr(tenants_edited_record, "to_dict")
            else vars(tenants_edited_record)
        )

    import jwt

    try:
        decode_jwt = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "decode_jwt": decode_jwt,
            "tenants_edited_record": tenants_edited_record,
        },
    }
    return res


async def delete_tenants_tenant_id(
    request: Request, db: Session, tenant_id: Union[int, float]
):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Tenants)
    query = query.filter(and_(models.Tenants.tenant_id == tenant_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tenants_deleted = record_to_delete.to_dict()
    else:
        tenants_deleted = record_to_delete

    import jwt

    try:
        decode_jwt = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"decode_jwt": decode_jwt, "tenants_deleted": tenants_deleted},
    }
    return res
