from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from src.external_api.service import service
from src.external_api.models import CatFactModel, CatImageModel, CatCombinedModel

router = APIRouter(prefix="/external", tags=["External API"])

@router.get("/fact", response_model=CatFactModel)
def get_cat_fact():
    try:
        return service.get_cat_fact()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/image", response_model=CatImageModel)
def get_cat_image():
    try:
        return service.get_cat_image()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/cat", response_model=CatCombinedModel)
def get_cat_info():
    try:
        return service.get_cat_info()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/cat/html", response_class=HTMLResponse)
def get_cat_html():
    try:
        result = service.get_cat_info()
        return f"""
        <html>
            <body>
                <div style="text-align:center;">
                    <img src="{result.image_url}" style="max-width:500px;"/>
                    <h3>{result.fact}</h3>
                </div>
            </body>
        </html>
        """
    except Exception as e:
        return f"<h3>Error: {e}</h3>"