-- 1. Which devices need repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';

-- 2. How many devices of each type does the lab have?
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type ORDER BY device_type;

-- 3. Which devices are spare and can be given out?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Spare';
