-- Creates the categories and expenses tables.
-- following the create_tables.sql and alter_items_table.sql scripts from your book professor Miller, the clean_architecture example using my expenses columns.

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

USE `expenses`;

-- --------------------------------------------------------

--
-- Table structure for tables `categories` and `expenses`
--

DROP TABLE IF EXISTS `expenses`;
DROP TABLE IF EXISTS `categories`;

CREATE TABLE `categories` (
  `id` int(11) UNSIGNED NOT NULL,
  `category` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

CREATE TABLE `expenses` (
  `id` int(11) UNSIGNED NOT NULL,
  `fk_category` int(11) UNSIGNED NOT NULL,
  `date` date NOT NULL,
  `description` varchar(255) NOT NULL,
  `amount` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Indexes for tables
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

ALTER TABLE `expenses`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for tables
--
ALTER TABLE `categories`
  MODIFY `id` int(11) UNSIGNED NOT NULL AUTO_INCREMENT;

ALTER TABLE `expenses`
  MODIFY `id` int(11) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- Foreign key: each expense points to one category
--
ALTER TABLE `expenses`
  ADD CONSTRAINT `fk_category` FOREIGN KEY (`fk_category`)
  REFERENCES `categories`(`id`) ON DELETE CASCADE ON UPDATE CASCADE;

COMMIT;