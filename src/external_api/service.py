import requests
from src.external_api.models import CatFactModel, CatImageModel, CatCombinedModel

class CatService:
    fact_url: str = "https://catfact.ninja/fact"
    image_url: str = "https://api.thecatapi.com/v1/images/search"

    def get_cat_fact(self) -> CatFactModel:
        response = requests.get(self.fact_url, timeout=10)
        response.raise_for_status()
        return CatFactModel(**response.json())

    def get_cat_image(self) -> CatImageModel:
        response = requests.get(self.image_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return CatImageModel(url=data[0]["url"])

    def get_cat_info(self) -> CatCombinedModel:
        fact = self.get_cat_fact()
        image = self.get_cat_image()
        return CatCombinedModel(fact=fact.fact, image_url=image.url)

service = CatService()