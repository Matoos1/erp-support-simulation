-- Frozen cycle count at 09:00. All quantities in cartons.
CREATE TABLE stock(sku TEXT, bin TEXT, erp INTEGER, counted INTEGER,
 PRIMARY KEY(sku,bin), CHECK(erp>=0 AND counted>=0));
INSERT INTO stock VALUES ('RICE-05','A01',32,20),('RICE-05','B04',8,20),
 ('TEA-02','A02',15,15),('TEA-02','B05',10,10);
CREATE TABLE transfers(ref TEXT PRIMARY KEY, sku TEXT, src TEXT, dst TEXT,
 qty INTEGER CHECK(qty>0), scanned TEXT, status TEXT);
INSERT INTO transfers VALUES ('T103','TEA-02','A02','B05',5,'08:21','posted'),
 ('T104','RICE-05','A01','B04',12,'08:42','pending');
CREATE VIEW exceptions AS
 SELECT sku,bin,erp,counted,counted-erp AS variance FROM stock WHERE counted<>erp;
-- Only a candidate until a supervisor verifies the scan and recount.
CREATE VIEW candidates AS
 SELECT t.* FROM transfers t
 JOIN exceptions s ON t.sku=s.sku AND t.src=s.bin AND s.variance=-t.qty
 JOIN exceptions d ON t.sku=d.sku AND t.dst=d.bin AND d.variance=t.qty
 WHERE t.status='pending';
