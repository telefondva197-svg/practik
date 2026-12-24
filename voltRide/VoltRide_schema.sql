-- VoltRide: пример DDL в стиле PostgreSQL
CREATE TABLE users (
  user_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(255) NOT NULL UNIQUE,
  phone VARCHAR(20) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  payment_token VARCHAR(255),
  driver_license_verified BOOLEAN NOT NULL DEFAULT FALSE,
  age_verified BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  is_deleted BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE parking_zones (
  zone_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  city VARCHAR(100) NOT NULL,
  polygon_geo TEXT NOT NULL,
  zone_type VARCHAR(20) NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE tariffs (
  tariff_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  vehicle_type VARCHAR(20) NOT NULL CHECK (vehicle_type IN ('car','scooter')),
  minute_price DECIMAL(10,2) NOT NULL CHECK (minute_price >= 0),
  unlock_fee DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (unlock_fee >= 0),
  currency CHAR(3) NOT NULL DEFAULT 'RUB',
  valid_from TIMESTAMP NOT NULL,
  valid_to TIMESTAMP,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  CHECK (valid_to IS NULL OR valid_to > valid_from)
);

CREATE TABLE vehicles (
  vehicle_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  zone_id BIGINT REFERENCES parking_zones(zone_id),
  tariff_id BIGINT NOT NULL REFERENCES tariffs(tariff_id),
  qr_code VARCHAR(32) NOT NULL UNIQUE,
  vehicle_type VARCHAR(20) NOT NULL CHECK (vehicle_type IN ('car','scooter')),
  battery_level SMALLINT CHECK (battery_level BETWEEN 0 AND 100),
  fuel_level DECIMAL(5,2) CHECK (fuel_level BETWEEN 0 AND 100),
  status VARCHAR(20) NOT NULL DEFAULT 'free'
    CHECK (status IN ('free','booked','in_trip','service')),
  last_latitude DECIMAL(9,6) CHECK (last_latitude BETWEEN -90 AND 90),
  last_longitude DECIMAL(9,6) CHECK (last_longitude BETWEEN -180 AND 180),
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE trips (
  trip_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  user_id BIGINT NOT NULL REFERENCES users(user_id),
  vehicle_id BIGINT NOT NULL REFERENCES vehicles(vehicle_id),
  tariff_id BIGINT NOT NULL REFERENCES tariffs(tariff_id),
  start_at TIMESTAMP NOT NULL,
  end_at TIMESTAMP,
  start_latitude DECIMAL(9,6),
  start_longitude DECIMAL(9,6),
  end_latitude DECIMAL(9,6),
  end_longitude DECIMAL(9,6),
  total_minutes INTEGER CHECK (total_minutes >= 0),
  total_cost DECIMAL(12,2) CHECK (total_cost >= 0),
  status VARCHAR(20) NOT NULL CHECK (status IN ('active','completed','cancelled')),
  CHECK (end_at IS NULL OR end_at >= start_at)
);

CREATE TABLE payments (
  payment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  trip_id BIGINT NOT NULL REFERENCES trips(trip_id),
  user_id BIGINT NOT NULL REFERENCES users(user_id),
  amount DECIMAL(12,2) NOT NULL CHECK (amount >= 0),
  currency CHAR(3) NOT NULL DEFAULT 'RUB',
  status VARCHAR(20) NOT NULL CHECK (status IN ('pending','succeeded','failed','refunded')),
  provider_tx_id VARCHAR(100) UNIQUE,
  idempotency_key VARCHAR(100) NOT NULL UNIQUE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  paid_at TIMESTAMP
);

CREATE TABLE trip_photos (
  photo_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  trip_id BIGINT NOT NULL REFERENCES trips(trip_id),
  object_storage_key VARCHAR(500) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  photo_type VARCHAR(20) NOT NULL DEFAULT 'finish'
);

CREATE TABLE telemetry (
  telemetry_id BIGINT GENERATED ALWAYS AS IDENTITY,
  vehicle_id BIGINT NOT NULL REFERENCES vehicles(vehicle_id),
  trip_id BIGINT REFERENCES trips(trip_id),
  recorded_at TIMESTAMP NOT NULL,
  latitude DECIMAL(9,6) NOT NULL CHECK (latitude BETWEEN -90 AND 90),
  longitude DECIMAL(9,6) NOT NULL CHECK (longitude BETWEEN -180 AND 180),
  battery_level SMALLINT CHECK (battery_level BETWEEN 0 AND 100),
  speed DECIMAL(6,2) CHECK (speed >= 0),
  PRIMARY KEY (telemetry_id, recorded_at)
) PARTITION BY RANGE (recorded_at);

CREATE INDEX idx_trips_user_status ON trips(user_id, status);
CREATE INDEX idx_trips_vehicle_start ON trips(vehicle_id, start_at);
CREATE INDEX idx_vehicles_status_zone ON vehicles(status, zone_id);
CREATE INDEX idx_payments_trip_status ON payments(trip_id, status);
CREATE INDEX idx_telemetry_vehicle_time ON telemetry(vehicle_id, recorded_at);
