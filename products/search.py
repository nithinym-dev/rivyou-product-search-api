from .models import Product

def calculate_relevance_score(product, query):
    query_lower = query.lower().strip()
    category_lower = product.category.lower()
    tags_lower = [t.lower() for t in (product.tags or [])]

    name_lower = product.product_name.lower()
    desc_lower = product.product_description.lower()

    if query_lower in category_lower or category_lower in query_lower:
        matching_tags = sum(1 for t in tags_lower if query_lower in t)
        tag_bonus = min(matching_tags / 5, 0.30)
        score = 0.70 + tag_bonus
        return round(score, 4), "Category match"

    exact_tag_match = query_lower in tags_lower        
    partial_tag_match = any(query_lower in t for t in tags_lower) 

    if exact_tag_match:
        score = 0.65   
        return round(score, 4), f"Tag match ({query})"

    if partial_tag_match:
        score = 0.50   
        return round(score, 4), f"Tag match (partial: {query})"

    name_match = query_lower in name_lower
    desc_match = query_lower in desc_lower

    if name_match and desc_match:
        score = 0.35  
        return round(score, 4), "Name and description match"

    if name_match:
        score = 0.30
        return round(score, 4), "Product name match"

    if desc_match:
        score = 0.15
        return round(score, 4), "Description match"
    return 0.0, "No match"


def search_products(query, limit=20, category_filter=None):
    if not query or not query.strip():
        return {'total_results': 0, 'results': []}

    query = query.strip()
    query_lower = query.lower()
    products = Product.objects.all()

    if category_filter:
        products = products.filter(category__iexact=category_filter)
    scored = []
    for product in products:
        score, reason = calculate_relevance_score(product, query_lower)
        if score > 0: 
            scored.append({
                'product': product,
                'score': score,
                'reason': reason
            })
    scored.sort(key=lambda x: x['score'], reverse=True)

    total = len(scored)
    scored = scored[:limit]
    results = []
    for item in scored:
        p = item['product']
        results.append({
            'id': p.id,
            'product_name': p.product_name,
            'category': p.category,
            'tags': p.tags,
            'relevance_score': item['score'],
            'rank_reason': item['reason']
        })

    return {
        'total_results': total,
        'results': results
    }