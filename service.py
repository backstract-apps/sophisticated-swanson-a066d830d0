from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_user_settings(request: Request, db: Session):

    query = db.query(models.UserSettings)

    user_settings_all = query.all()
    user_settings_all = (
        [new_data.to_dict() for new_data in user_settings_all]
        if user_settings_all
        else user_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_all": user_settings_all},
    }
    return res


async def get_user_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    user_settings_one = query.first()

    user_settings_one = (
        (
            user_settings_one.to_dict()
            if hasattr(user_settings_one, "to_dict")
            else vars(user_settings_one)
        )
        if user_settings_one
        else user_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_one": user_settings_one},
    }
    return res


async def post_user_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserSettings,
):
    user_id: Union[int, float] = raw_data.user_id
    sensitivity: float = raw_data.sensitivity
    volume: float = raw_data.volume
    graphics_quality: str = raw_data.graphics_quality
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "volume": volume,
        "user_id": user_id,
        "sensitivity": sensitivity,
        "created_at_dt": created_at_dt,
        "graphics_quality": graphics_quality,
    }
    new_user_settings = models.UserSettings(**record_to_be_added)
    db.add(new_user_settings)
    db.commit()
    # db.refresh(new_user_settings)
    user_settings_inserted_record = new_user_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_inserted_record": user_settings_inserted_record},
    }
    return res


async def put_user_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserSettingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    sensitivity: float = raw_data.sensitivity
    volume: float = raw_data.volume
    graphics_quality: str = raw_data.graphics_quality
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))
    user_settings_edited_record = query.first()

    if user_settings_edited_record:
        for key, value in {
            "id": id,
            "volume": volume,
            "user_id": user_id,
            "sensitivity": sensitivity,
            "created_at_dt": created_at_dt,
            "graphics_quality": graphics_quality,
        }.items():
            setattr(user_settings_edited_record, key, value)

        db.commit()

        # db.refresh(user_settings_edited_record)

        user_settings_edited_record = (
            user_settings_edited_record.to_dict()
            if hasattr(user_settings_edited_record, "to_dict")
            else vars(user_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_edited_record": user_settings_edited_record},
    }
    return res


async def delete_user_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserSettings)
    query = query.filter(and_(models.UserSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_settings_deleted = record_to_delete.to_dict()
    else:
        user_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_settings_deleted": user_settings_deleted},
    }
    return res


async def get_leaderboard_entries(request: Request, db: Session):

    query = db.query(models.LeaderboardEntries)

    leaderboard_entries_all = query.all()
    leaderboard_entries_all = (
        [new_data.to_dict() for new_data in leaderboard_entries_all]
        if leaderboard_entries_all
        else leaderboard_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_all": leaderboard_entries_all},
    }
    return res


async def get_leaderboard_entries_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    leaderboard_entries_one = query.first()

    leaderboard_entries_one = (
        (
            leaderboard_entries_one.to_dict()
            if hasattr(leaderboard_entries_one, "to_dict")
            else vars(leaderboard_entries_one)
        )
        if leaderboard_entries_one
        else leaderboard_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_one": leaderboard_entries_one},
    }
    return res


async def post_leaderboard_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaderboardEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    score: Union[int, float] = raw_data.score
    kills: Union[int, float] = raw_data.kills
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "kills": kills,
        "score": score,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_leaderboard_entries = models.LeaderboardEntries(**record_to_be_added)
    db.add(new_leaderboard_entries)
    db.commit()
    # db.refresh(new_leaderboard_entries)
    leaderboard_entries_inserted_record = new_leaderboard_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_inserted_record": leaderboard_entries_inserted_record
        },
    }
    return res


async def put_leaderboard_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaderboardEntriesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    score: Union[int, float] = raw_data.score
    kills: Union[int, float] = raw_data.kills
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))
    leaderboard_entries_edited_record = query.first()

    if leaderboard_entries_edited_record:
        for key, value in {
            "id": id,
            "kills": kills,
            "score": score,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(leaderboard_entries_edited_record, key, value)

        db.commit()

        # db.refresh(leaderboard_entries_edited_record)

        leaderboard_entries_edited_record = (
            leaderboard_entries_edited_record.to_dict()
            if hasattr(leaderboard_entries_edited_record, "to_dict")
            else vars(leaderboard_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_edited_record": leaderboard_entries_edited_record
        },
    }
    return res


async def get_game_saves(request: Request, db: Session):

    query = db.query(models.GameSaves)

    game_saves_all = query.all()
    game_saves_all = (
        [new_data.to_dict() for new_data in game_saves_all]
        if game_saves_all
        else game_saves_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_all": game_saves_all},
    }
    return res


async def get_game_saves_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))

    game_saves_one = query.first()

    game_saves_one = (
        (
            game_saves_one.to_dict()
            if hasattr(game_saves_one, "to_dict")
            else vars(game_saves_one)
        )
        if game_saves_one
        else game_saves_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_one": game_saves_one},
    }
    return res


async def post_game_saves(
    request: Request,
    db: Session,
    raw_data: schemas.PostGameSaves,
):
    user_id: Union[int, float] = raw_data.user_id
    current_level: Union[int, float] = raw_data.current_level
    health: Union[int, float] = raw_data.health
    save_data: str = raw_data.save_data
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "health": health,
        "user_id": user_id,
        "save_data": save_data,
        "created_at_dt": created_at_dt,
        "current_level": current_level,
    }
    new_game_saves = models.GameSaves(**record_to_be_added)
    db.add(new_game_saves)
    db.commit()
    # db.refresh(new_game_saves)
    game_saves_inserted_record = new_game_saves.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_inserted_record": game_saves_inserted_record},
    }
    return res


async def put_game_saves_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGameSavesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    current_level: Union[int, float] = raw_data.current_level
    health: Union[int, float] = raw_data.health
    save_data: str = raw_data.save_data
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))
    game_saves_edited_record = query.first()

    if game_saves_edited_record:
        for key, value in {
            "id": id,
            "health": health,
            "user_id": user_id,
            "save_data": save_data,
            "created_at_dt": created_at_dt,
            "current_level": current_level,
        }.items():
            setattr(game_saves_edited_record, key, value)

        db.commit()

        # db.refresh(game_saves_edited_record)

        game_saves_edited_record = (
            game_saves_edited_record.to_dict()
            if hasattr(game_saves_edited_record, "to_dict")
            else vars(game_saves_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_edited_record": game_saves_edited_record},
    }
    return res


async def delete_game_saves_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        game_saves_deleted = record_to_delete.to_dict()
    else:
        game_saves_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_deleted": game_saves_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "username": username,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "username": username,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_game_assets(request: Request, db: Session):

    query = db.query(models.GameAssets)

    game_assets_all = query.all()
    game_assets_all = (
        [new_data.to_dict() for new_data in game_assets_all]
        if game_assets_all
        else game_assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_assets_all": game_assets_all},
    }
    return res


async def get_game_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameAssets)
    query = query.filter(and_(models.GameAssets.id == id))

    game_assets_one = query.first()

    game_assets_one = (
        (
            game_assets_one.to_dict()
            if hasattr(game_assets_one, "to_dict")
            else vars(game_assets_one)
        )
        if game_assets_one
        else game_assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_assets_one": game_assets_one},
    }
    return res


async def post_game_assets(
    request: Request,
    db: Session,
    raw_data: schemas.PostGameAssets,
):
    asset_key: str = raw_data.asset_key
    asset_url: str = raw_data.asset_url
    asset_type: str = raw_data.asset_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "asset_key": asset_key,
        "asset_url": asset_url,
        "asset_type": asset_type,
        "created_at_dt": created_at_dt,
    }
    new_game_assets = models.GameAssets(**record_to_be_added)
    db.add(new_game_assets)
    db.commit()
    # db.refresh(new_game_assets)
    game_assets_inserted_record = new_game_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_assets_inserted_record": game_assets_inserted_record},
    }
    return res


async def put_game_assets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGameAssetsId,
):
    id: Union[int, float] = raw_data.id
    asset_key: str = raw_data.asset_key
    asset_url: str = raw_data.asset_url
    asset_type: str = raw_data.asset_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.GameAssets)
    query = query.filter(and_(models.GameAssets.id == id))
    game_assets_edited_record = query.first()

    if game_assets_edited_record:
        for key, value in {
            "id": id,
            "asset_key": asset_key,
            "asset_url": asset_url,
            "asset_type": asset_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(game_assets_edited_record, key, value)

        db.commit()

        # db.refresh(game_assets_edited_record)

        game_assets_edited_record = (
            game_assets_edited_record.to_dict()
            if hasattr(game_assets_edited_record, "to_dict")
            else vars(game_assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_assets_edited_record": game_assets_edited_record},
    }
    return res


async def delete_leaderboard_entries_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaderboard_entries_deleted = record_to_delete.to_dict()
    else:
        leaderboard_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_deleted": leaderboard_entries_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_game_assets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameAssets)
    query = query.filter(and_(models.GameAssets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        game_assets_deleted = record_to_delete.to_dict()
    else:
        game_assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_assets_deleted": game_assets_deleted},
    }
    return res
