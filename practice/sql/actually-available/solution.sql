select count(*) as available_products
from products
where in_stock = True
