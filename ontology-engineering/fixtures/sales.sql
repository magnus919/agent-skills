CREATE TABLE customer(tenant TEXT, id INTEGER, region TEXT, PRIMARY KEY(tenant,id));
INSERT INTO customer VALUES ('A',1,'East'),('A',2,'West'),('B',1,'North');
CREATE TABLE sale(id INTEGER PRIMARY KEY,tenant TEXT,buyer INTEGER,payer INTEGER,
                  gross_cents INTEGER,recognized_cents INTEGER);
INSERT INTO sale VALUES (1,'A',1,2,10000,6000),(2,'A',2,1,4000,4000);
CREATE TABLE line(sale_id INTEGER,item TEXT);
INSERT INTO line VALUES (1,'book'),(1,'pen'),(2,'bag');
CREATE VIEW payer_v1 AS SELECT id,tenant,payer AS party FROM sale;
CREATE VIEW payer_v2 AS SELECT id,tenant,buyer AS party FROM sale;
