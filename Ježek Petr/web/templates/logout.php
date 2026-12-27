<?php

// Spusteni relace uzivatele
session_start();

// Odstraneni udaju o prihlaseni
session_unset();

// Ukonceni relace
session_destroy();

// Presmerovani na uvodni stranku
header("Location: index.html");
exit();