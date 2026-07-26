import re


class SEOService:
    """
    Affiliate AI OS
    SEO + AEO + GEO Generator
    """

    def __init__(self):
        pass

    # ------------------------------------------
    # Clean Product Name
    # ------------------------------------------

    def clean_name(self, name: str) -> str:

        if not name:
            return ""

        name = re.sub(r"\s+", " ", name)

        return name.strip()

    # ------------------------------------------
    # SEO Title
    # ------------------------------------------

    def generate_seo_title(self, name, price):

        name = self.clean_name(name)

        return f"Buy {name} Online at Best Price ₹{int(price)} | Premium Quality"

    # ------------------------------------------
    # Pinterest Title
    # ------------------------------------------

    def generate_pinterest_title(self, name, price):

        name = self.clean_name(name)

        return f"{name} Under ₹{int(price)} | Best Amazon Deal"

    # ------------------------------------------
    # Pinterest Description
    # ------------------------------------------

    def generate_description(self, name, price):

        name = self.clean_name(name)

        return (
            f"Discover the {name} at just ₹{int(price)}. "
            f"Premium quality, stylish design, and one of the best Amazon affiliate deals. "
            f"Perfect for gifting, daily use, and smart shopping. "
            f"Save this pin and shop now!"
        )

    # ------------------------------------------
    # Amazon Description
    # ------------------------------------------

    def generate_amazon_description(self, name):

        name = self.clean_name(name)

        return (
            f"{name} is designed with premium quality materials "
            f"to provide durability, comfort, and modern style. "
            f"It is suitable for everyday use and makes a perfect gift."
        )

    # ------------------------------------------
    # GEO Keywords
    # ------------------------------------------

    def generate_geo_keywords(self, name):

        name = self.clean_name(name)

        keywords = [

            name,

            f"Best {name}",

            f"{name} India",

            f"{name} Amazon",

            f"{name} Online",

            f"Affordable {name}",

            f"Trending {name}",

            f"{name} Under Budget",

            f"{name} Deals",

            f"Premium {name}",

        ]

        return keywords

    # ------------------------------------------
    # AEO Keywords
    # ------------------------------------------

    def generate_aeo_keywords(self, name):

        name = self.clean_name(name)

        keywords = [

            f"What is {name}?",

            f"Is {name} worth buying?",

            f"Best {name} under budget",

            f"Should I buy {name}?",

            f"Top features of {name}",

            f"Why buy {name}?",

        ]

        return keywords

    # ------------------------------------------
    # Hashtags
    # ------------------------------------------

    def generate_hashtags(self, name):

        words = name.replace("-", " ").split()

        hashtags = []

        hashtags.append("#AmazonFinds")
        hashtags.append("#AmazonDeals")
        hashtags.append("#BestDeals")
        hashtags.append("#ShopNow")
        hashtags.append("#AffiliateMarketing")
        hashtags.append("#OnlineShopping")
        hashtags.append("#PinterestFinds")
        hashtags.append("#TrendingProducts")

        for word in words:

            word = word.replace(",", "")

            if len(word) > 2:
                hashtags.append(f"#{word}")

        return hashtags[:20]

    # ------------------------------------------
    # Complete SEO Package
    # ------------------------------------------

    def generate_package(self, product):

        (
            product_id,
            name,
            price,
            affiliate_url,
            image_url,
            description,
            pinterest_status,
            seo_status,
            created_at,
        ) = product

        package = {

            "seo_title":
                self.generate_seo_title(name, price),

            "pinterest_title":
                self.generate_pinterest_title(name, price),

            "description":
                self.generate_description(name, price),

            "amazon_description":
                self.generate_amazon_description(name),

            "hashtags":
                self.generate_hashtags(name),

            "geo_keywords":
                self.generate_geo_keywords(name),

            "aeo_keywords":
                self.generate_aeo_keywords(name),
        }

        return package