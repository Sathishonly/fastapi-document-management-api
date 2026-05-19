import time

from fastapi import Request

from app.core.logger import logger


async def loggingmiddleware(

    request: Request,

    call_next
):

    starttime = time.time()

    logger.info(

        f"Request Started | "

        f"Method: {request.method} | "

        f"URL: {request.url.path}"
    )

    response = await call_next(request)

    processtime = time.time() - starttime

    logger.info(

        f"Response Completed | "

        f"Status Code: {response.status_code} | "

        f"Process Time: {processtime:.4f} sec"
    )

    return response