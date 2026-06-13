from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AttendanceRecords(BaseModel):
    user_id: int
    check_in_time_dt: Optional[Any]=None
    check_out_time_dt: Optional[Any]=None
    check_in_latitude: Optional[float]=None
    check_in_longitude: Optional[float]=None
    check_in_address: Optional[str]=None
    check_out_latitude: Optional[float]=None
    check_out_longitude: Optional[float]=None
    check_out_address: Optional[str]=None
    attendance_date: str
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAttendanceRecords(BaseModel):
    user_id: int
    check_in_time_dt: Optional[Any]=None
    check_out_time_dt: Optional[Any]=None
    check_in_latitude: Optional[float]=None
    check_in_longitude: Optional[float]=None
    check_in_address: Optional[str]=None
    check_out_latitude: Optional[float]=None
    check_out_longitude: Optional[float]=None
    check_out_address: Optional[str]=None
    attendance_date: str
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaveRequests(BaseModel):
    user_id: int
    leave_type: str
    start_date: str
    end_date: str
    reason: str
    status: str
    admin_remark: Optional[str]=None
    decided_by_user_id: Optional[Union[int, float]]=None
    submitted_at_dt: Any
    decided_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLeaveRequests(BaseModel):
    user_id: int
    leave_type: str
    start_date: str
    end_date: str
    reason: str
    status: str
    admin_remark: Optional[str]=None
    decided_by_user_id: Optional[Union[int, float]]=None
    submitted_at_dt: Any
    decided_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    username: str
    full_name: str
    department: Optional[str]=None
    role: str
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    username: str
    full_name: str
    department: Optional[str]=None
    role: str
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAttendanceRecords(BaseModel):
    user_id: Union[int, float] = Field(...)
    check_in_time_dt: Optional[str]=None
    check_out_time_dt: Optional[str]=None
    check_in_latitude: Optional[Any]=None
    check_in_longitude: Optional[Any]=None
    check_in_address: Optional[str]=None
    check_out_latitude: Optional[Any]=None
    check_out_longitude: Optional[Any]=None
    check_out_address: Optional[str]=None
    attendance_date: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaveRequests(BaseModel):
    user_id: Union[int, float] = Field(...)
    leave_type: str = Field(..., max_length=20)
    start_date: str = Field(..., max_length=100)
    end_date: str = Field(..., max_length=100)
    reason: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    admin_remark: Optional[str]=None
    decided_by_user_id: Optional[Union[int, float]]=None
    submitted_at_dt: str = Field(..., max_length=100)
    decided_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaveRequestsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    leave_type: str = Field(..., max_length=20)
    start_date: str = Field(..., max_length=100)
    end_date: str = Field(..., max_length=100)
    reason: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    admin_remark: Optional[str]=None
    decided_by_user_id: Optional[Union[int, float]]=None
    submitted_at_dt: str = Field(..., max_length=100)
    decided_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    full_name: str = Field(..., max_length=100)
    department: Optional[str]=None
    role: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    full_name: str = Field(..., max_length=100)
    department: Optional[str]=None
    role: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceRecordsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    check_in_time_dt: Optional[str]=None
    check_out_time_dt: Optional[str]=None
    check_in_latitude: Optional[Any]=None
    check_in_longitude: Optional[Any]=None
    check_in_address: Optional[str]=None
    check_out_latitude: Optional[Any]=None
    check_out_longitude: Optional[Any]=None
    check_out_address: Optional[str]=None
    attendance_date: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
