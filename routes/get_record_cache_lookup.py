from fastapi import APIRouter, HTTPException, Depends
from db.connection import get_connection
import psycopg
import requests
from dotenv import load_dotenv
import os
import json

cache_lookup_router = APIRouter(prefix="/cachebarcode")