# How to judge evidence

![Four levels of confidence](images/evidence.png)

## Four levels

The level belongs to a **link** between two people, not to a person.

| Level | Use it when | On the tree |
|---|---|---|
| `document` | A record states this relation, and it is clearly about these two people | A written sheet on the card of everyone found in the records |
| `family` | Relatives confirm it and nothing contradicts it, but no document exists | A crossed-out sheet when the page knows who confirmed it, and "confirmed by family" in the panel |
| `likely` | Documents point to it, but the record that states it is missing | A wave, with the reason |
| `question` | A candidate, or a name with two possible owners | An amber outline and a question mark |

## The person and the link

A baptism can be perfectly clear and still belong to a stranger. So keep two claims apart:

- **This person is in the records.** The record goes on the person.
- **This person is your relative.** The record goes on the link, if it states the link.

Your kinship to someone is only as sure as the weakest link on the way to them. If one link is `likely`, everyone behind it is at most `likely`, however good their own records are. When that one link is proven, the whole branch is.

So search for the link that most people depend on. `check_family.py` lists them in that order.

## Copies are not a second proof

A parish copy, a consistory copy, an index entry and a printed list made from the book are one record. Mark them with `copy_of`. A second proof comes from another event: a marriage, a death, a household list.

## Write the reason, not only the label

Weak:

> Likely great-great-grandfather.

Useful:

> **Why likely and not certain.** The kinship rests on Petro being the son of Ivan and Maria. His 1905 birth record has not been found: books for those years are not online. The parents were identified because their names, three older children and the village match the family story.
>
> **What would settle it.** Petro's 1905 baptism, or his marriage record.

## Before you accept a match

1. Does the age fit within two or three years? Clerks rounded, and people did not know.
2. Is it the same village, not just the same district?
3. Is the father's name confirmed? In East Slavic records the patronymic gives it.
4. Do the siblings match?
5. Did you look for someone else with the same name?
6. Did this person die as a child? Check deaths before building on a birth.
7. Can the ages of the children and grandchildren work?

The last one is quick and strong. If a candidate was born 97 years before the first grandchild, look harder at the other one.

## When sources disagree

Do not pick one quietly. Keep both, name both sources, and note why they might differ.

**Start from human error.** A clerk copied last year's list, misheard a father's name or wrote the neighbour's. Whoever read the page later may have misread it. Relatives mix up brothers. So a single contradiction is not proof of two people, just as a single agreement is not proof of one.

An example with invented names. Two lists call a man Danylo son of Ivan. Three censuses and his son's baptism call him son of Oleksii. House, wife, children and ages agree in all six. This is one man, and two lists copied one mistake. Follow Oleksii, and keep Ivan in the note with both codes.

Split them only when something that cannot be a slip disagrees: two wives alive at once, children born too close together, a death before a later record, or both men in the same list.

Other reasons for a difference:

- A birth year changed on purpose, to join an army or avoid being taken for labour.
- One name in several forms: church, state and home versions.
- A widow recorded under her husband's surname.
- A child named after a sibling who died.

Once the family settles it, write the decision down and take it off the list of open questions.

## What an empty search proves

| You searched | Zero results means |
|---|---|
| An index of the whole parish book | The person is probably not in that book under that spelling |
| A site that indexes part of its scans | Very little |
| A book you read page by page | Not there, if every page was legible |
| A site that returned an error or an empty page | Nothing |
