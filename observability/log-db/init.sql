CREATE TABLE IF NOT EXISTS logs (
    time   timestamptz NOT NULL,
    log    text,
    stream text
);

CREATE INDEX IF NOT EXISTS logs_time_idx ON logs (time DESC);
