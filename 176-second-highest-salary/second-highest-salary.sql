
select max(salary) as SecondHighestSalary
from Employee
where salary<(
    select max(salary)
    from Employee
)
order by SecondHighestSalary desc 
limit 1;