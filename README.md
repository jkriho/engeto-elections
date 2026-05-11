
POPIS PROJEKTU 

    Aplikace umožňuje stahovat výsledky voleb roku 2017 a následně výsledky uložit do definovaného csv souboru
    Výchozí stránka s výsledky voleb se nachází na https://www.volby.cz/pls/ps2017nss/ps3?xjazyk=CZ.
    Zde kliknutím na "X" [Výběr obce] u příslušné "Územní úrovně" získaš url na kterém jsou jednotlivé obce s volebními výsledky.
    Toto url pak použiješ jako jeden z parametrů aplikace.

Instalace knihoven 

    Před použitím aplikace nainstaluj knihovny které jsou v rámci projektu použity
    Seznam knihoven je uveden v souboru requirements.txt
    Instalaci knihoven provedeš najednou zadáním : 
        
         pip install -r requirements.txt 

Spuštění 

    Spuštění provedeš v příkazové řádce zadáním názvu hlavního scriptu a uvedením dvou parametrů. 
    První parametr obsahuje url územního celku která se má zpracovat, druhý parametr obsahuje název csv souboru do 
    kterého se výsledky uloží 

    python main.py <url územního celku> <výsledný soubor.csv>

    Příklad spuštění :

        územní celek Kutná hora : python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2105" "vysledky_kutna_hora.csv" 
        územní celek Kutná hora : python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107" "vysledky_mlada_boleslav.csv" 

    Během stahování je reportován průběh : 
        Stahuji seznam obcí z https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2105...
        Stáhnuty výsledky pro obec : Adamov
        Stáhnuty výsledky pro obec : Bernardov
        .
        .        
        Stáhnuty výsledky pro obec : Žehušice
        Stáhnuty výsledky pro obec : Žleby
        Výsledky voleb uloženy do : vysledky_kutna_hora.csv     
    
    Výsledný soubor obsahuje data v následujícím formátu 
        code,location,registered,envelopes,valid,Občanskádemokratickástrana,Řádnároda-Vlasteneckáunie,CESTAODPOVĚDNÉSPOLEČNOSTI,Českástr.sociálnědemokrat.,RadostnéČesko,STAROSTOVÉANEZÁVISLÍ,Komunistickástr.ČechaMoravy,Stranazelených,"ROZUMNÍ-stopmigraci,diktát.EU",Stranasvobodnýchobčanů,Blokprotiislam.-Obran.domova,Občanskádemokratickáaliance,Českápirátskástrana,UnieH.A.V.E.L.,ReferendumoEvropskéunii,TOP09,ANO2011,Dobrávolba2016,SPR-Republ.str.Čsl.M.Sládka,Křesť.demokr.unie-Čs.str.lid.,Českástrananárodněsociální,REALISTÉ,SPORTOVCI,Dělnic.str.sociálníspravedl.,Svob.apř.dem.-T.Okamura(SPD),StranaPrávObčanů
        531367,Adamov,102,74,72,5,0,0,9,0,8,14,0,2,0,0,0,7,0,0,0,21,0,0,2,0,0,0,0,4,0
        531111,Bernardov,157,89,89,5,0,0,1,0,7,14,0,1,1,0,0,11,1,0,0,30,0,2,1,0,1,0,1,11,2
        533971,Bílé Podolí,502,299,299,18,1,0,30,0,30,24,1,5,2,0,0,11,0,0,4,136,0,1,3,0,0,1,2,30,0
        530964,Bludov,28,23,23,5,0,0,3,0,2,1,0,0,0,0,0,4,0,0,0,5,0,0,1,0,0,0,0,2,0
        .
        .
        .

