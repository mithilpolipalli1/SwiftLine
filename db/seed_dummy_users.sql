-- 25 dummy users
INSERT INTO users (phone_number, name) VALUES
('9876543210','Arjun Mehta'),
('9123456780','Priya Nair'),
('9988776655','Rohit Verma'),
('9654321098','Sneha Kapoor'),
('9345678901','Vikram Singh'),
('9871234560','Divya Reddy'),
('9012345678','Karan Joshi'),
('9456789012','Meera Pillai'),
('9567890123','Amit Sharma'),
('9678901234','Pooja Iyer'),
('9789012345','Suresh Patel'),
('9890123456','Anjali Gupta'),
('9901234567','Rahul Das'),
('9112233445','Neha Rao'),
('9223344556','Sameer Khan'),
('9334455667','Kavya Nambiar'),
('9445566778','Tarun Bose'),
('9556677889','Riya Choudhary'),
('9667788990','Aditya Menon'),
('9778899001','Sonal Pandey'),
('9889900112','Harish Tiwari'),
('9990011223','Preeti Saxena'),
('9001122334','Manish Dubey'),
('9112334456','Lakshmi Krishnan'),
('9223445567','Farhan Siddiqui')
ON CONFLICT (phone_number) DO NOTHING;

-- OTP sessions (all valid, expires 5 min from now)
INSERT INTO otp_sessions (phone_number, otp_code, expires_at, is_used) VALUES
('9876543210','482910', NOW()+INTERVAL'5 minutes', false),
('9123456780','371044', NOW()+INTERVAL'5 minutes', false),
('9988776655','559201', NOW()+INTERVAL'5 minutes', false),
('9654321098','103847', NOW()+INTERVAL'5 minutes', false),
('9345678901','920183', NOW()+INTERVAL'5 minutes', false),
('9871234560','774521', NOW()+INTERVAL'5 minutes', false),
('9012345678','663890', NOW()+INTERVAL'5 minutes', false),
('9456789012','215634', NOW()+INTERVAL'5 minutes', false),
('9567890123','889012', NOW()+INTERVAL'5 minutes', false),
('9678901234','442367', NOW()+INTERVAL'5 minutes', false),
('9789012345','531789', NOW()+INTERVAL'5 minutes', false),
('9890123456','097654', NOW()+INTERVAL'5 minutes', false),
('9901234567','348210', NOW()+INTERVAL'5 minutes', false),
('9112233445','760934', NOW()+INTERVAL'5 minutes', false),
('9223344556','183045', NOW()+INTERVAL'5 minutes', false),
('9334455667','624719', NOW()+INTERVAL'5 minutes', false),
('9445566778','905123', NOW()+INTERVAL'5 minutes', false),
('9556677889','417836', NOW()+INTERVAL'5 minutes', false),
('9667788990','258401', NOW()+INTERVAL'5 minutes', false),
('9778899001','739512', NOW()+INTERVAL'5 minutes', false),
('9889900112','864023', NOW()+INTERVAL'5 minutes', false),
('9990011223','512678', NOW()+INTERVAL'5 minutes', false),
('9001122334','391045', NOW()+INTERVAL'5 minutes', false),
('9112334456','678234', NOW()+INTERVAL'5 minutes', false),
('9223445567','820156', NOW()+INTERVAL'5 minutes', false);

-- Subscriptions (3 users have no plan: 9012345678, 9901234567, 9667788990)
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE-16, CURRENT_DATE+12, 'active'   FROM users u WHERE u.phone_number='9876543210' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 1, CURRENT_DATE-25, CURRENT_DATE+3,  'active'   FROM users u WHERE u.phone_number='9123456780' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 5, CURRENT_DATE-178,CURRENT_DATE+187,'active'   FROM users u WHERE u.phone_number='9988776655' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 2, CURRENT_DATE-35, CURRENT_DATE-7,  'expired'  FROM users u WHERE u.phone_number='9654321098' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 4, CURRENT_DATE-15, CURRENT_DATE+41, 'active'   FROM users u WHERE u.phone_number='9345678901' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE-21, CURRENT_DATE+7,  'active'   FROM users u WHERE u.phone_number='9871234560' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 1, CURRENT_DATE-32, CURRENT_DATE-4,  'expired'  FROM users u WHERE u.phone_number='9456789012' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 2, CURRENT_DATE-9,  CURRENT_DATE+19, 'active'   FROM users u WHERE u.phone_number='9567890123' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 5, CURRENT_DATE-64, CURRENT_DATE+301,'active'   FROM users u WHERE u.phone_number='9678901234' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 4, CURRENT_DATE-4,  CURRENT_DATE+52, 'active'   FROM users u WHERE u.phone_number='9789012345' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE-26, CURRENT_DATE+2,  'active'   FROM users u WHERE u.phone_number='9890123456' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 2, CURRENT_DATE-4,  CURRENT_DATE+24, 'active'   FROM users u WHERE u.phone_number='9112233445' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 1, CURRENT_DATE-12, CURRENT_DATE+16, 'active'   FROM users u WHERE u.phone_number='9223344556' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 5, CURRENT_DATE-145,CURRENT_DATE+220,'active'   FROM users u WHERE u.phone_number='9334455667' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 4, CURRENT_DATE-60, CURRENT_DATE-4,  'expired'  FROM users u WHERE u.phone_number='9445566778' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE-19, CURRENT_DATE+9,  'active'   FROM users u WHERE u.phone_number='9556677889' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 2, CURRENT_DATE-22, CURRENT_DATE+6,  'active'   FROM users u WHERE u.phone_number='9778899001' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 1, CURRENT_DATE-7,  CURRENT_DATE+21, 'active'   FROM users u WHERE u.phone_number='9889900112' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 5, CURRENT_DATE-220,CURRENT_DATE+145,'active'   FROM users u WHERE u.phone_number='9990011223' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 4, CURRENT_DATE-23, CURRENT_DATE+33, 'active'   FROM users u WHERE u.phone_number='9001122334' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE-30, CURRENT_DATE-2,  'expired'  FROM users u WHERE u.phone_number='9112334456' ON CONFLICT DO NOTHING;
INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 2, CURRENT_DATE-14, CURRENT_DATE+14, 'active'   FROM users u WHERE u.phone_number='9223445567' ON CONFLICT DO NOTHING;
