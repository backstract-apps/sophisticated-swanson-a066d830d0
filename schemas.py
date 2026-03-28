from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaderboardEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    kills: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLeaderboardEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    kills: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    save_data: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    save_data: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    sensitivity: Optional[float]=None
    volume: Optional[float]=None
    graphics_quality: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    sensitivity: Optional[float]=None
    volume: Optional[float]=None
    graphics_quality: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameAssets(BaseModel):
    asset_key: Optional[str]=None
    asset_url: Optional[str]=None
    asset_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGameAssets(BaseModel):
    asset_key: Optional[str]=None
    asset_url: Optional[str]=None
    asset_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    sensitivity: Optional[Any]=None
    volume: Optional[Any]=None
    graphics_quality: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    sensitivity: Optional[Any]=None
    volume: Optional[Any]=None
    graphics_quality: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboardEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    kills: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardEntriesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    kills: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    save_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameSavesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    save_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameAssets(BaseModel):
    asset_key: Optional[str]=None
    asset_url: Optional[str]=None
    asset_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameAssetsId(BaseModel):
    id: Union[int, float] = Field(...)
    asset_key: Optional[str]=None
    asset_url: Optional[str]=None
    asset_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameSavesIdQueryParams(BaseModel):
    """Query parameter validation for get_game_saves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameSavesIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_saves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_game_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
