from src.api.dependence import async_session_dep, async_curr_customer_dep
from src.schemas import schemas


async def create_order(order: schemas.OrderCreate, customer: async_curr_customer_dep, session: async_session_dep):
    pass