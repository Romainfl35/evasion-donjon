# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Romain FLEURIEL(A) - Colette GBETOKPE(B)
Outil(s) d'IA utilisé(s) : Copilot
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? lu automatiquement par copilote

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-18 - Aide fin jalon 1 Auteur A

- **Objectif** : Comprendre pourquoi il y a une erreur lors des combats
- **Prompt** (copier le prompt exact) :
  ```
  il y a une erreur lors du lancement de la partie (mode 1 ou 2) lorsque le héros rencontre un monstre de nombruex message d'erreur apparaisse. Le problème vient probablemenbt de la fonction combat, explique moi le problème sans modifier le code, juste avec le chat
  ```
- **Résultat** : Erreur identifié et clairement expliqué
- **Gardé / rejeté** : j'ai accepté ses résultats et appliqué ses indication
- **Vérifié** : main à été lancer et est déboguer
- **Appris** : ne pas oublier les _ devant les attribut comme pour heros._nom l'erreur venait de là dans la fonction

Aide fin jalon 2 Auteur A

- **Objectif** : Comprendre pourquoi il y a une erreur lors du chemin le plus sur
- **Prompt** (copier le prompt exact) :
  ```
  il y a une erreur lors du lancement de la partie en mode 4 un message d'erreru apparait, explique moi le problème sans modifier le code, juste avec le chat
  ```
- **Résultat** : Erreur identifié et clairement expliqué
- **Gardé / rejeté** : j'ai accepté ses résultats et appliqué ses indication
- **Vérifié** : main à été lancer et est déboguer
- **Appris** : le héros mourrait lors de la recherche d'un chemin sur et donc la fonction suivre chemin ne pouvait pas correctement se lancer
---

## Entrée 2 - AAAA-MM-JJ - Codé sans IA : ...

- **Ce que j'ai codé moi-même** :
- **Difficulté rencontrée et comment je l'ai résolue** :

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
la description de Guerrier dit qu'il frappe autant que sa force: avec une force de 6,attaquer() renvoie donc 6.il n'y a pas de if puisque l'attaque ne dépend d'aucune condition/ quand j'ai demandé à l'IA d'utiliser des if pour que je comprenne mieux ce qu'il fait.

Dans archer, au niveau de attaquer(), s'il n'a plus de flèche, l'archer donne un coup de dague qui inflige 2 dégâts. Sinon, il dépense une flèche random.random() tire une valeur au hasard: si elle est inférieure à sa dextérité, le tir touche et inflige 10 dégâts;sinon , il rate et inflige 0.

- Ce qu'elle a mal fait / ce qu'on a dû corriger :


## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
