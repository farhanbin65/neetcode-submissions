-- Write your query below
select name
from customers as c 
where c.id not in (select customer_id from orders o where c.id = o.customer_id)