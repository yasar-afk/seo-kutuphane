import json

def generate_faq_schema(questions_answers):
    """
    questions_answers: list of dicts with 'question' and 'answer' keys.
    """
    faq_list = []
    for qa in questions_answers:
        q = qa.get('question', '').strip()
        a = qa.get('answer', '').strip()
        if q and a:
            faq_list.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a
                }
            })
            
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": faq_list
    }
    return json.dumps(schema, indent=2, ensure_ascii=False)

def generate_article_schema(headline, author_name, publisher_name, publisher_logo, date_pub, date_mod, image_url, description):
    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline,
        "description": description,
        "image": image_url,
        "datePublished": date_pub,
        "dateModified": date_mod or date_pub,
        "author": {
            "@type": "Person",
            "name": author_name
        },
        "publisher": {
            "@type": "Organization",
            "name": publisher_name,
            "logo": {
                "@type": "ImageObject",
                "url": publisher_logo
            }
        }
    }
    # Clean empty values
    return json.dumps({k: v for k, v in schema.items() if v}, indent=2, ensure_ascii=False)

def generate_product_schema(name, image, description, sku, brand, price, currency, availability, rating_val, review_count):
    schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": name,
        "image": image,
        "description": description,
        "sku": sku,
        "brand": {
            "@type": "Brand",
            "name": brand
        }
    }
    
    if price:
        schema["offers"] = {
            "@type": "Offer",
            "priceCurrency": currency or "TRY",
            "price": price,
            "itemCondition": "https://schema.org/NewCondition",
            "availability": f"https://schema.org/{availability or 'InStock'}"
        }
        
    if rating_val and review_count:
        schema["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": rating_val,
            "reviewCount": review_count
        }
        
    return json.dumps(schema, indent=2, ensure_ascii=False)

def generate_howto_schema(name, description, total_time, steps):
    """
    steps: list of dicts with 'name' and 'text' keys
    """
    step_list = []
    for idx, s in enumerate(steps):
        s_name = s.get('name', '').strip()
        s_text = s.get('text', '').strip()
        if s_text:
            step_list.append({
                "@type": "HowToStep",
                "position": idx + 1,
                "name": s_name or f"Adım {idx + 1}",
                "text": s_text
            })
            
    schema = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": name,
        "description": description,
        "totalTime": total_time,
        "step": step_list
    }
    return json.dumps(schema, indent=2, ensure_ascii=False)

def generate_breadcrumb_schema(items):
    """
    items: list of dicts with 'name' and 'url'
    """
    item_list = []
    for idx, item in enumerate(items):
        name = item.get('name', '').strip()
        url = item.get('url', '').strip()
        if name and url:
            item_list.append({
                "@type": "ListItem",
                "position": idx + 1,
                "name": name,
                "item": url
            })
            
    schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": item_list
    }
    return json.dumps(schema, indent=2, ensure_ascii=False)

def generate_local_business_schema(name, image, address, telephone, price_range, opening_hours, latitude, longitude):
    schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": name,
        "image": image,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": address
        },
        "telephone": telephone,
        "priceRange": price_range or "$$"
    }
    
    if opening_hours:
        schema["openingHours"] = opening_hours # e.g. "Mo-Fr 09:00-18:00"
        
    if latitude and longitude:
        schema["geo"] = {
            "@type": "GeoCoordinates",
            "latitude": latitude,
            "longitude": longitude
        }
        
    return json.dumps(schema, indent=2, ensure_ascii=False)

def generate_person_schema(name, job_title, same_as_links, image_url):
    schema = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": name,
        "jobTitle": job_title,
        "image": image_url,
        "sameAs": [link.strip() for link in same_as_links if link.strip()]
    }
    return json.dumps({k: v for k, v in schema.items() if v}, indent=2, ensure_ascii=False)

def generate_organization_schema(name, url, logo, same_as_links):
    schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": name,
        "url": url,
        "logo": logo,
        "sameAs": [link.strip() for link in same_as_links if link.strip()]
    }
    return json.dumps({k: v for k, v in schema.items() if v}, indent=2, ensure_ascii=False)

def generate_video_schema(name, description, thumbnail_url, upload_date, content_url, embed_url):
    schema = {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": name,
        "description": description,
        "thumbnailUrl": thumbnail_url,
        "uploadDate": upload_date,
        "contentUrl": content_url,
        "embedUrl": embed_url
    }
    return json.dumps({k: v for k, v in schema.items() if v}, indent=2, ensure_ascii=False)
