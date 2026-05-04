-- Tables
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    phone_number VARCHAR(15) UNIQUE NOT NULL,
    name VARCHAR(100) DEFAULT 'Customer',
    email VARCHAR(100),
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS otp_sessions (
    id SERIAL PRIMARY KEY,
    phone_number VARCHAR(15) NOT NULL,
    otp_code VARCHAR(6) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    expires_at TIMESTAMP NOT NULL,
    is_used BOOLEAN DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS data_plans (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    data_label VARCHAR(50),
    validity_days INTEGER NOT NULL,
    voice_calls VARCHAR(50) DEFAULT 'Unlimited',
    sms_count INTEGER DEFAULT 100,
    benefits JSONB,
    is_popular BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS user_subscriptions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    plan_id INTEGER REFERENCES data_plans(id),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS sessions (
    id SERIAL PRIMARY KEY,
    session_token VARCHAR(255) UNIQUE NOT NULL,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_otp_phone ON otp_sessions(phone_number);
CREATE INDEX IF NOT EXISTS idx_session_token ON sessions(session_token);
CREATE INDEX IF NOT EXISTS idx_sub_user ON user_subscriptions(user_id);

-- Plans (5 plans, IDs will be 1–5)
INSERT INTO data_plans (name, price, data_label, validity_days, voice_calls, sms_count, benefits, is_popular) VALUES
('Starter Pack', 199, '1.5 GB/day', 28, 'Unlimited', 100,
 '["100 SMS/day","Airtel Thanks Benefits","Free Hellotunes"]', false),
('Smart Plus', 299, '2 GB/day', 28, 'Unlimited', 100,
 '["100 SMS/day","1 Month JioHotstar Free","Free Hellotunes","Airtel Thanks Benefits"]', false),
('Premium 399', 399, '2.5 GB/day', 28, 'Unlimited', 100,
 '["100 SMS/day","3 Months JioHotstar Free","Free Hellotunes","Wynk Music Free","Airtel Thanks Benefits"]', true),
('Super Value', 599, '3 GB/day', 56, 'Unlimited', 100,
 '["100 SMS/day","6 Months JioHotstar Free","Free Hellotunes","Wynk Music Premium","Apollo 24|7 Circle","Airtel Thanks Benefits"]', false),
('Annual Saver', 2999, '2.5 GB/day', 365, 'Unlimited', 100,
 '["100 SMS/day","1 Year JioHotstar Free","Free Hellotunes","Wynk Music Premium","Apollo 24|7 Circle","Shaw Academy Courses","Priority Customer Support","Airtel XStream Premium"]', false)
ON CONFLICT DO NOTHING;

-- Test user (phone: 9999999999, plan expires in 5 days)
INSERT INTO users (phone_number, name, email)
VALUES ('9999999999','Rahul Sharma','rahul@example.com')
ON CONFLICT (phone_number) DO NOTHING;

INSERT INTO user_subscriptions (user_id, plan_id, start_date, end_date, status)
SELECT u.id, 3, CURRENT_DATE - 23, CURRENT_DATE + 5, 'active'
FROM users u WHERE u.phone_number = '9999999999'
ON CONFLICT DO NOTHING;
