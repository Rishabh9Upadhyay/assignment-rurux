USE bank;

SELECT c.customer_number, c.firstname, c.lastname 
FROM customer c
join loan l on c.customer_number = l.customer_number
group by c.customer_number, c.firstname, c.lastname
having count(DISTINCT l.branch_id) >= 2
and SUM(l.amount) = (SELECT MAX(total_amount) from (SELECT SUM(amount) as total_amount from loan group by customer_number having count(DISTINCT, branch_id)>=2) as temp);

-- I wrote this query by assuming the database in my mind and wrote the solution of the virtual database. 