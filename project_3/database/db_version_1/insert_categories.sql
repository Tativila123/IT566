-- Inserts the five default categories.
-- I'm following the insert_test_data.sql script from Professor Miller's
-- clean_architecture example and used my expense categories.

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

USE `expenses`;

INSERT INTO `categories` (category) values('Food');
INSERT INTO `categories` (category) values('Rent');
INSERT INTO `categories` (category) values('Transportation');
INSERT INTO `categories` (category) values('Bills');
INSERT INTO `categories` (category) values('Others');

COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;