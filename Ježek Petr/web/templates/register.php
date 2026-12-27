<?php

// Pripojeni k databazi
require_once __DIR__ . "/../db.php";

// Nacteni udaju z formulare
$username = trim($_POST["username"] ?? "");
$password = $_POST["password"] ?? "";
$confirm_password = $_POST["confirm_password"] ?? "";

// Kontrola vyplneni udaju
if ($username === "" || $password === "" || $confirm_password === "") {
    exit("Vyplnte vsechna pole.");
}

// Kontrola shody hesel
if ($password !== $confirm_password) {
    exit("Hesla se neshoduji.");
}

// Kontrola delky hesla
if (strlen($password) < 6 || strlen($password) > 72) {
    exit("Heslo musi mit 6 az 72 bajtu.");
}

// Kontrola dostupnosti uzivatelskeho jmena
$dotaz = $spojeni->prepare('SELECT id FROM "user" WHERE jmeno = ?');
$dotaz->execute([$username]);

if ($dotaz->fetch()) {
    exit("Uzivatelske jmeno je jiz obsazeno.");
}

// Hashovani hesla
$heslo_hash = password_hash($password, PASSWORD_BCRYPT);

// Vlozeni noveho uzivatele do databaze
try {
    $dotaz = $spojeni->prepare('INSERT INTO "user" (jmeno, heslo) VALUES (?, ?)');
    $dotaz->execute([$username, $heslo_hash]);
} catch (PDOException $chyba) {
    exit("Registrace se nezdarila.");
}

// Presmerovani na prihlaseni
header("Location: login.html");
exit();