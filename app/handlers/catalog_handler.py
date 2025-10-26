import json
from app.core.kafka_client import publish_message
from app.core.llm_client import generate_description
from app.core.cache import get_cache, set_cache

class CatalogHandler:
  def handle_product_created(self,event_value: str):
    data = json.loads(event_value)
    product_id = data['id']
    name = data['name']
    category = data.get("category", "")
    features = data.get("features", [])

    cache_key = f"desc:{product_id}"
    cached = get_cache(cache_key)

    if cached:
        print(f"[CACHE HIT] Product {product_id}")
        description = cached

    else:
        print(f"[AI GENERATION] Product {product_id}: {name}")
        description = generate_description(name, category, features)
        set_cache(cache_key, description)

    output = {
        "product_id": product_id,
        "description_ai": description
    }

    publish_message(
        topic="product.generated.description",
        key=str(product_id),
        value=json.dumps(output)
    )