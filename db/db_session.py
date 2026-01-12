# from sqlalchemy.orm import sessionmaker
from contextlib import asynccontextmanager

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker  #, AsyncSession

from functools import wraps

DATABASE_URL = "sqlite+aiosqlite:///data/database.db"

async_engine = create_async_engine(url=DATABASE_URL, pool_size=10, max_overflow=15)
# async_session = sessionmaker(async_engine, expire_on_commit=False, class_=AsyncSession)
AsyncSessionLocal = async_sessionmaker(bind=async_engine, expire_on_commit=False)


# async def get_db():
#     async with async_session() as session:
#         yield session


def with_session(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        async with AsyncSessionLocal() as session:
            try:
                result = await func(*args, session=session, **kwargs)
                await session.commit()
                return result
            except IntegrityError:
                await session.rollback()
                raise
            except Exception:
                await session.rollback()
                raise
    return wrapper


# def with_session(func):
#     @wraps(func)
#     async def wrapper(*args, **kwargs):
#         async with AsyncSessionLocal() as session:
#             try:
#                 # Ищем позицию параметра 'session' в сигнатуре функции
#                 import inspect
#                 sig = inspect.signature(func)
#                 params = list(sig.parameters.keys())
#
#                 # Находим индекс параметра 'session' (после 'self')
#                 session_idx = params.index('session')
#
#                 # Вставляем session в нужную позицию
#                 new_args = list(args)
#                 if session_idx < len(new_args):
#                     new_args[session_idx] = session
#                 else:
#                     new_args.insert(session_idx, session)
#
#                 result = await func(*new_args, **kwargs)
#                 await session.commit()
#                 return result
#             except Exception as e:
#                 await session.rollback()
#                 raise e
#
#     return wrapper