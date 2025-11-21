-- Total loans per branch
select branches.branch_name,
       count(loans.loan_id) as total_loans
from loans
join branches on branches.branch_id = loans.branch_id
group by branches.branch_name;

-- customers with overdue loans
select customers.customer_id, customers.customer_name, loans.loan_id, loans.loan_amount
from loans
join customers on customers.customer_id = loans.customer_id
where loans.loan_status = 'overdue';

-- average loan amount by type
select loan_type,avg(loan_amount) as avg_loan_amount from loans group by loan_type;

-- defaulted loans by segment
select customers.segment,
       count(loans.loan_id) as defaulted_loans
from loans
join customers on customers.customer_id = loans.customer_id
where loans.loan_status = 'defaulted'
group by customers.segment;

-- rank branch by number of defaulters
select branches.branch_name,
       count(loans.loan_id) as total_defaulters,
       rank() over (order by count(loans.loan_id) desc) as rank_branch
from loans
join branches on branches.branch_id = loans.branch_id
where loans.loan_status = 'defaulted'
group by branches.branch_name;

-- count of loans approved VS rejected per branch
select branches.branch_name,
       sum(case when approved_status = 'approved' then 1 else 0 end) as approved,
       sum(case when approved_status = 'rejected' then 1 else 0 end) as rejected
from loans
join branches on branches.branch_id = loans.branch_id
group by branches.branch_name;

-- high risk customers
select customers.customer_id,
       customers.customer_name,
       count(loans.loan_id) as loan_count,
       sum(loans.loan_amount) as total_exposure
from customers
join loans on customers.customer_id = loans.customer_id
where loans.loan_status in ('defaulted', 'overdue')
group by customers.customer_id, customers.customer_name
having total_exposure > 50000;