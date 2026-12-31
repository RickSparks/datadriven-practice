select u.age_bucket, round(sum(ad.revenue), 2) as total_revenue
from users u
join ad_impressions ad on u.user_id = ad.user_id
where age_bucket is not null
group by age_bucket
order by total_revenue desc
