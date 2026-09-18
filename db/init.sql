-- Verified medical facts for RAG retrieval
CREATE TABLE IF NOT EXISTS verified_facts (
    id          SERIAL PRIMARY KEY,
    content     TEXT NOT NULL,
    source      TEXT,
    category    TEXT,
    language    TEXT DEFAULT 'en',
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_verified_facts_fts
    ON verified_facts USING gin(to_tsvector('english', content));

-- Message audit log
CREATE TABLE IF NOT EXISTS message_log (
    id           SERIAL PRIMARY KEY,
    sender       TEXT NOT NULL,
    message_text TEXT NOT NULL,
    truth_score  NUMERIC(5,2),
    label        TEXT,
    is_viral     BOOLEAN DEFAULT FALSE,
    viral_count  INTEGER DEFAULT 0,
    processed_at TIMESTAMPTZ DEFAULT NOW()
);

-- Seed a handful of verified facts
INSERT INTO verified_facts (content, source, category, language) VALUES
('The COVID-19 vaccines approved by WHO are safe and effective at preventing severe illness.',
 'WHO', 'vaccination', 'en'),
('Drinking bleach or disinfectants is extremely dangerous and does not prevent or treat COVID-19.',
 'CDC', 'covid-19', 'en'),
('5G technology does not spread viruses. COVID-19 is transmitted by respiratory droplets.',
 'WHO', 'covid-19', 'en'),
('Vaksin COVID-19 yang diluluskan oleh KKM Malaysia adalah selamat dan berkesan.',
 'KKM', 'vaccination', 'ms'),
('Tiada kajian saintifik yang membuktikan bahawa bawang putih boleh menyembuhkan HIV atau kanser.',
 'WHO', 'alternative-medicine', 'ms'),
('Regular exercise of 150 minutes per week significantly reduces risk of cardiovascular disease.',
 'WHO', 'lifestyle', 'en'),
('Antibiotics are ineffective against viral infections such as the common cold or influenza.',
 'WHO', 'medication', 'en')
ON CONFLICT DO NOTHING;
