<?php
ini_set("display_errors", 1);
error_reporting(E_ALL);

// Spusteni relace uzivatele
session_start();

// Pripojeni k databazi
require_once __DIR__ . "/../db.php";

// Nacteni vysledku hracu
$sql = 'SELECT u.jmeno, h.score, h.cas, h.vytvoreno
        FROM hra h
        JOIN "user" u ON h.user_id = u.id
        ORDER BY h.score DESC';

// Zpracovani SQL dotazu
$dotaz = $spojeni->prepare($sql);
$dotaz->execute();
$vysledky = $dotaz->fetchAll(PDO::FETCH_ASSOC);

// Nacteni HTML sablony
$html = file_get_contents(__DIR__ . "/vysledky.html");

// Priprava radku tabulky
$radky = "";
$poradi = 1;

// Vytvoreni radku tabulky
foreach ($vysledky as $vysledek) {
    $radky .= "<tr>";
    $radky .= "<td>" . $poradi . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["jmeno"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["score"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["cas"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["vytvoreno"]) . "</td>";
    $radky .= "</tr>";
    $poradi++;
}

// Vlozeni vysledku do HTML sablony
$html = str_replace("<!-- Vysledky z databaze -->", $radky, $html);

// Zobrazeni prihlaseneho uzivatele
if (isset($_SESSION["user_id"])) {
    $jmeno = htmlspecialchars($_SESSION["username"]);
    $informace = "<p>Přihlášen jako: $jmeno</p>";
    $informace .= '<a href="logout.php">Odhlásit se</a>';
} else {
    $informace = "<p>Nejste přihlášen.</p>";
}

$html = str_replace("<!-- Prihlaseny uzivatel -->", $informace, $html);

// Zobrazeni stranky
echo $html;