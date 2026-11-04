-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1:3306
-- Généré le : mer. 04 nov. 2026 à 15:18
-- Version du serveur : 8.3.0
-- Version de PHP : 8.2.18

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `voitures`
--

-- --------------------------------------------------------

--
-- Structure de la table `capteurs`
--

DROP TABLE IF EXISTS `capteurs`;
CREATE TABLE IF NOT EXISTS `capteurs` (
  `num_Capteur` int NOT NULL AUTO_INCREMENT,
  `nom_Capteur` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `emplacement` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`num_Capteur`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `capteurs`
--

INSERT INTO `capteurs` (`num_Capteur`, `nom_Capteur`, `emplacement`) VALUES
(2, 'Capteur temp', 'Salle B12');

-- --------------------------------------------------------

--
-- Structure de la table `mesurandes`
--

DROP TABLE IF EXISTS `mesurandes`;
CREATE TABLE IF NOT EXISTS `mesurandes` (
  `num_Mesure` int NOT NULL AUTO_INCREMENT,
  `lib_Mesure` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `unite_Mesurandes` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`num_Mesure`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `mesurandes`
--

INSERT INTO `mesurandes` (`num_Mesure`, `lib_Mesure`, `unite_Mesurandes`) VALUES
(1, 'Température', '°C');

-- --------------------------------------------------------

--
-- Structure de la table `mesure`
--

DROP TABLE IF EXISTS `mesure`;
CREATE TABLE IF NOT EXISTS `mesure` (
  `id_Mesure` int NOT NULL AUTO_INCREMENT,
  `num_Capteur` int NOT NULL,
  `num_Mesure` int NOT NULL,
  `date_Mesure` datetime NOT NULL,
  `val_Mesure` float DEFAULT NULL,
  PRIMARY KEY (`id_Mesure`),
  KEY `num_Capteur` (`num_Capteur`),
  KEY `num_Mesure` (`num_Mesure`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `mesure`
--

INSERT INTO `mesure` (`id_Mesure`, `num_Capteur`, `num_Mesure`, `date_Mesure`, `val_Mesure`) VALUES
(1, 2, 1, '2026-11-04 15:33:00', 21.5);

-- --------------------------------------------------------

--
-- Structure de la table `user`
--

DROP TABLE IF EXISTS `user`;
CREATE TABLE IF NOT EXISTS `user` (
  `id_user` int NOT NULL,
  `nom_User` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `mdp_User` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `autor_User` tinyint NOT NULL DEFAULT '0',
  UNIQUE KEY `id_user` (`id_user`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `user`
--

INSERT INTO `user` (`id_user`, `nom_User`, `mdp_User`, `autor_User`) VALUES
(0, 'admin', 'scrypt:32768:8:1$7OkTOZl8qkFY9HM2$a423cb029f1449df633e0df050a36fa181370e779882e9cf558213806e36b67eb2383c612ed2b7b29ea11c148b4084c89e3764fe18c2931945cd91b835c0b80c', 1);

--
-- Contraintes pour les tables déchargées
--

--
-- Contraintes pour la table `mesure`
--
ALTER TABLE `mesure`
  ADD CONSTRAINT `mesure_ibfk_1` FOREIGN KEY (`num_Capteur`) REFERENCES `capteurs` (`num_Capteur`),
  ADD CONSTRAINT `mesure_ibfk_2` FOREIGN KEY (`num_Mesure`) REFERENCES `mesurandes` (`num_Mesure`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
