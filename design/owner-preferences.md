# Owner design preferences

**Personal preferences and questions, not universal design truths or newly adopted shared rules.** Read these before design work across our products. Preserve them as review inputs; test their interpretation rather than silently promoting or dismissing them.

The Russian quotations below are the owner's exact words from the 2026-11-08 review. Headings and IDs are editorial navigation only. Agent interpretations live in the separate [proposal](proposals/operator-system.md). Existing shared rules remain in the [design index](README.md).

The owner clarified the status:

> Просто я то, что тебе описало, то, что мне лично нравится. То есть давай это так и пометим

Keep SPECQ-P1–SPECQ-P11 stable when adding later feedback. Only the owner changes the personal statements. An agent may flag a conflict or propose an interpretation in the proposal, with evidence and tradeoffs; it must not edit the quotation to make that interpretation appear owner-authored. A later adopted rule links back to the preference and records its scope. A preference may remain personal, be revised or be rejected without rewriting its source.

## SPECQ-P1 — Icon-first clarity

**Owner preference:**

> 1) наглядность. то что можно показать значком с тултипом - надо показывать значком с тултипом а не словом писать. давай это как генерик правильно закрепим

## SPECQ-P2 — Compact time and dates

**Owner preference:**

> 2) то же к наглядности - у нас в проектах там описано как корооткое время показывать как показывать ago как показывать дату и т.д. - это очень важно для меня - показывать в короткой и удобно форме инфу.

## SPECQ-P3 — Visual navigation anchors

**Owner question and preference:**

> 3) если у нас есть разделы или меню или секции - у apple есть какие-то прнципы на этот счет? показывать у разделов меню юникод иконки - чтобы у селовека формаировались визуальные якоря по которым легко навигировать

## SPECQ-P4 — Everyday operator components

**Owner priority:**

> 4) списки, таблицы, фильтры, формы - это я считаю один из самых важных элементов. потому что с эти оператор работает каждый день
> и они должны быть проработаны до максимального UX/UI - на этом я прям огромный упор делал бы

## SPECQ-P5 — Reference system, with room to disagree

**Owner references, preference and uncertainty:**

> 5) давай определимся с системой референсов
> я тебе даю
> mac app bama https://www.youtube.com/watch?v=gN6wl-OX8-Q
> apple design skills https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md
>
> но это возможно не лучшиый вариант. я просто apple доверяю - у них с UX/UI всегда было не плохо но не могу сказать что мое представление о дизайне 1-в-1 совпадает с apple. у них все таки для казуалов дизайн а я делаю продукт для профессионалов
>
> но может я не прав и у apple все супер. но у них иного важных нюансов

## SPECQ-P6 — Fast, stable live information

**Owner preference and examples:**

> 6) я не знаю как это лучше описать - но это принцип быстроты на стабильности у страницы которая постоянно обновляется инфой. чтобы контент/числа не скакали, чтобы визуально показывало что обновилось - мне очень нравятся дешборды биржи - когда там видно сразу по цифре - она на несколько секунд цвет анимировано меняет - и так видно она растет или падает. ну что-то в этом духе мен очень нравится. + прокрутка и флоу списков и таблицы - чтобы прокрутка была нативной быстрой, не скачашей при добавлении контента пока ты скролишь - ну короче это очень важно - то как пользователь прокручивает и как страница ощущается

## SPECQ-P7 — No added direction arrow

**Owner preference:**

> стрелка направления я считаю слабым - это появляется лишний символ и смещение контента

## SPECQ-P8 — Reuse TaskQ icons

**Owner requirement:**

> 1) значки используй те что мы используем в taskq - пусть система будет единая

## SPECQ-P9 — Searchable scope and large collections

**Owner requirement:**

> 2) не делай списка проектов - их может быть 20-30 - ты же не будешь их списком показывать, эту глупо - нужны удобные контролы которые будут поддерживать тысячи айтемов, миллионы и триллионы - если мы говорим про воркеров и статистику

## SPECQ-P10 — Design the development system as a whole

**Owner direction:**

> ну и работый крупными мазками. ты мне щас показал список задач который хуже чем у нас в taskq. а мы работаем над системой управления и настройкой разработки - каталоги, пайплайн, статистика и.д. то что ты мне показываешь - смысла в этом вообще нет

## SPECQ-P11 — Infinite scrolling with filters

**Owner requirement:**

> еще добавь требование - пагинацию использовать если только без нее не обойтись. везде должен быть бесконеная прокрутка с фильтрами

## SPECQ-P12 — Contextual workspace personalization

**Owner clarification and requirement:**

> про favorites ты меня не понял. ты сделал раздел favorites - что туда попадает непонятно. я говорю что в любом каталоге или списке или часто используемом тахономии - должно быть удобное меню - пинить или обозначать как favorite что тебе интересно. например в левом меню - можно запинить пункты которые тебе нужны. или в списке бенчмарков - запинить нужные тебе бенчмарки - и т.д. - как общий принцип юзабилити и подстройки рабочего места и данных под оператора

## SPECQ-P13 — Design book before page composition

**Owner requirement and review feedback:**

> слово pin встречается на странице около 10 раз
> в меню - уродское центрирование по центру, без иконок экшена
> нагромождение кнопок с надписями

> я по-моему про все это составлял инструкции в спеке по дизайну? разве их там нет? что нежно сделать чтобы они учитывались при составлении дизайна? давай начнем с дизайн бука - и будет складывать туда контролы и подход и уже потом его использовать для дизайна страниц. нам стрктуру добавить в дизайнерские работы - предложи как лучше сделать и постороить нашу с тобой работу

## SPECQ-P14 — Informational popups only

**Owner requirement:**

> Добавь в спеку мое требование, что никаких всплывающих окна, которые не являются чисто информативными. То есть, если там надо с окном работать, если это рабочий инструмент, там есть какие-то контролы, там формы или что-то еще, этого никаких для этого всплывающих окон использовать нельзя.

## SPECQ-P15 — Apply icon-first rules to return actions

**Owner review feedback:**

> Там просто ссылка back to navigation.
> то, что можно сделать там стрелочкой назад, и вообще непонятно, нужно ли это вообще

These excerpts concern a navigation Back action, not the numeric direction indicator rejected in SPECQ-P7. Agent implementation decisions remain separate from these owner inputs.

## SPECQ-P16 — Distinguishable action-area surface

**Owner feedback on specimen09:**

> Единственное, в этом варианте я бы добавил сейчас выпадающее меню оно совсем без фона в целом мне конечно не против но мне кажется как будто это не очень

This records a visual concern, not an exception to SPECQ-P14's prohibition on working popup surfaces. The proposed background treatment belongs in the component reference.

## Current disposition

All sixteen entries are recorded personal inputs. None is newly promoted to a universal rule by this document. Some overlap existing rules; that overlap is identified in the proposal, without claiming that the owner's entire preference is already implemented or validated. Future reviews assess the preference, the agent's interpretation and the resulting interface separately.
