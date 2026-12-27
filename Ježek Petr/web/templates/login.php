<?php

// Spusteni relace uzivatele
session_start();

// Pripojeni k databazi
require_once __DIR__ . "/../db.php";

// Nacteni udaju z formulare
$username = trim($_POST["username"] ?? "");
$password = $_POST["password"] ?? "";

// Kontrola vyplneni udaju
if ($username === "" || $password === "") {
    exit("Vyplnte vsechna pole.");
}

// Vyhledani uzivatele
$dotaz = $spojeni->prepare('SELECT id, jmeno, heslo FROM "user" WHERE jmeno = ?');
$dotaz->execute([$username]);
$uzivatel = $dotaz->fetch(PDO::FETCH_ASSOC);

// Kontrola existence uzivatele
if (!$uzivatel) {
    exit("Nespravne uzivatelske jmeno nebo heslo.");
}

// Overeni hesla
if (!password_verify($password, $uzivatel["heslo"])) {
    exit("Nespravne uzivatelske jmeno nebo heslo.");
}

// Prihlaseni uzivatele
session_regenerate_id(true);
$_SESSION["user_id"] = $uzivatel["id"];
$_SESSION["username"] = $uzivatel["jmeno"];

// Presmerovani na vysledky
header("Location: vysledky.php");
exit();