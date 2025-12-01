CREATE TABLE parents (parent TEXT, child TEXT);

INSERT INTO parents VALUES
  ('ace', 'bella'),
  ('ace', 'charlie'),
  ('daisy', 'hank'),
  ('finn', 'ace'),
  ('finn', 'daisy'),
  ('finn', 'ginger'),
  ('ellie', 'finn');

CREATE TABLE dogs (name TEXT, fur TEXT, height INTEGER);

INSERT INTO dogs VALUES
  ('ace',     'long',  26),
  ('bella',   'short', 52),
  ('charlie', 'long',  47),
  ('daisy',   'long',  46),
  ('ellie',   'short', 35),
  ('finn',    'curly', 32),
  ('ginger',  'short', 28),
  ('hank',    'curly', 31);

CREATE TABLE sizes (size TEXT, min INTEGER, max INTEGER);

INSERT INTO sizes VALUES
  ('toy',      24, 28),
  ('mini',     28, 35),
  ('medium',   35, 45),
  ('standard', 45, 60);


-- All dogs with parents ordered by decreasing height of their parent
CREATE TABLE by_parent_height AS
  SELECT child AS chil
  FROM  parents AS p, dogs  AS d
  WHERE p.parent = d.name
  ORDER BY d.height DESC;
  

-- The size of each dog
CREATE TABLE size_of_dogs AS
  SELECT name , size
  FROM dogs AS D ,sizes as s
  WHERE s.min < D.height and D.height <= s.max;


-- [Optional] Filling out this helper table is recommended
CREATE TABLE siblings AS
    SELECT a.child AS sibling1 , b.child AS sibling2
    FROm parents as a , parents as b
    where a.parent = b.parent and a.child < b.child
    Order BY a.child ASC;
-- Sentences about siblings that are the same size
CREATE TABLE sentences AS
  SELECT 'The two siblings, ' || a.sibling1 || ' and ' || a.sibling2 ||', have the same size: ' || c.size
  FROM siblings AS a, size_of_dogs AS b, size_of_dogs AS c
  where a.sibling1 = b.name AND a.sibling2 = c.name AND c.size = b.size;



-- Height range for each fur type where all of the heights differ by no more than 30% from the average height
CREATE TABLE low_variance AS
  SELECT fur , MAX(height) - MIN(height)
  FROM dogs 
  GROUP BY  fur
  HAVING MIN(height) >= AVG(height)*.7 AND MAX(height) <= AVG(height)*1.3;

