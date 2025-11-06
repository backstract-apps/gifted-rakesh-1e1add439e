from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None


class ReadParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadVehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostParkingRecords(BaseModel):
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    slot_number: Optional[int]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingRecordsRecordId(BaseModel):
    record_id: Optional[int]=None
    lot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    slot_number: Optional[int]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    owner_name: Optional[str]=None
    vehicle_type: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    lot_name: Optional[str]=None
    total_slots: Optional[int]=None
    available_slots: Optional[int]=None
    location: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutParkingLotsLotId(BaseModel):
    lot_id: Optional[int]=None
    lot_name: Optional[str]=None
    total_slots: Optional[int]=None
    available_slots: Optional[int]=None
    location: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutVehiclesVehicleId(BaseModel):
    vehicle_id: Optional[int]=None
    vehicle_number: Optional[str]=None
    owner_name: Optional[str]=None
    vehicle_type: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    username: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True

