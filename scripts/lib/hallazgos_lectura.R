# Lectura y recomendacion del paso 50 (50_hallazgos_reglas.R la carga con source(local = TRUE) y llama lectura()).
# Escrita para las corridas Ref, A, B, C, D del 2026-12-10 (comparacion_v21). Todas las cifras salen de TOT y D (paso 50);
# el texto es la interpretacion, y si las corridas son otras, lo dice y no escribe nada.
lectura <- function() {
  e <- setNames(names(ETQ), ETQ)
  if (!all(c("Ref", "A", "B", "C", "D") %in% names(e))) return(c("## 6 · Reading", "", "The reading below was written for runs Ref, A, B, C, D; these runs differ, so it is left out.", ""))
  T <- function(k) TOT[[e[[k]]]]; ag <- function(k, a) D[D$corrida == e[[k]] & D$ag == a, ]
  sal <- function(k) T(k)$sal / T(k)$nuevo
  sal1 <- function(k) { ch <- chico(e[[k]]); (T(k)$sal - ch) / (T(k)$nuevo - ch) }
  des <- function(k) T(k)$sac
  ush <- function(k) ag(k, "ushuaia"); raw <- ag("C", "rawson")
  F <- REP[[e[["C"]]]]$aglos[[unlist(REP[[e[["C"]]]]$orden)[base(unlist(REP[[e[["C"]]]]$orden)) == "rawson"]]]$flujos[["2020"]]
  dD <- D[D$corrida == e[["C"]], ]; bajos <- dD[dD$c20 / dD$g20 < 0.8, ]; saltos <- dD[dD$sal / dD$nuevo > 0.5, ]
  c("## 6 · Reading", "",
    "### What each change did", "",
    sprintf("- **Ref → A** (your settings on the v21 boundaries: protected areas off, fixed 2022 density cuts, no Overture fill, rule 1 off, `p2t` 70). Corrected built-up 2020 goes from %s to %s km² (%s of GISD30, was %s). Ushuaia - Río Grande, which the protected-area rule erased, goes from %s to %s of GISD30. Built-up that disappears in the next decade goes from %s to %s km².",
            f1(T("Ref")$c20), f1(T("A")$c20), p0(T("A")$c20 / T("A")$g20), p0(T("Ref")$c20 / T("Ref")$g20),
            p0(ush("Ref")$c20 / ush("Ref")$g20), p0(ush("A")$c20 / ush("A")$g20), f1(des("Ref")), f1(des("A"))),
    sprintf("- **A → B** (`p2b` 50: the 4 ha cap of rule 2 acts from percentile 50). The clearest gain in consistency: what disappears in the next decade drops from %s to %s km², because less open land is filled in one year and left open in the next. It costs %s km² of corrected built-up in 1990 and %s in 2020.",
            f1(des("A")), f1(des("B")), f1(T("A")$c90 - T("B")$c90), f1(T("A")$c20 - T("B")$c20)),
    sprintf("- **B → C** (protected areas back on, except where an Overture building is within 30 m). Almost no effect on the total (%s km² in 2020) and none on consistency (%s → %s km²). Ushuaia - Río Grande keeps %s of GISD30 (was %s in Ref): Pedro's exception fixes the case that made us drop the rule, and the rule still removes built-up in reserves with no building.",
            sg(T("C")$c20 - T("B")$c20), f1(des("B")), f1(des("C")), p0(ush("C")$c20 / ush("C")$g20), p0(ush("Ref")$c20 / ush("Ref")$g20)),
    sprintf("- **C → D** (Overture fill by buildings and parks in every year, Pedro). Adds %s km² to 1990 and %s to 2020, but what disappears in the next decade rises from %s to %s km² (back to Ref's %s) and growth 1990–2020 falls from %s to %s. Today's buildings and parks are put into 1990 and 2000; where the next decade's layer does not keep them, they show up as built-up that disappears, and the earlier years are inflated, which shrinks measured growth.",
            f1(T("D")$c90 - T("C")$c90), f1(T("D")$c20 - T("C")$c20), f1(des("C")), f1(des("D")), f1(des("Ref")),
            p0((T("C")$c20 - T("C")$c90) / T("C")$c90), p0((T("D")$c20 - T("D")$c90) / T("D")$c90)),
    if ("E" %in% names(e)) sprintf("- **D → E** (step 51 on D: going back from 2020, a pixel stays built in a year only if it is built in the next one). What disappears in the next decade goes from %s to %s km². It takes %s km² out of 1990 against D; 1990 ends at %s km², against %s in C and %s of GISD30 1990. Growth 1990–2020 is %s (C %s, D %s). E keeps the part of Pedro's fill that the later years confirm (the dense old centres) and drops the rest.",
            f1(des("D")), f1(des("E")), f1(T("D")$c90 - T("E")$c90), f1(T("E")$c90), f1(T("C")$c90), f1(T("E")$g90),
            p0((T("E")$c20 - T("E")$c90) / T("E")$c90), p0((T("C")$c20 - T("C")$c90) / T("C")$c90), p0((T("D")$c20 - T("D")$c90) / T("D")$c90)) else NULL, "",
    "### Recommendation", "",
    sprintf("**Run C** (`%s`). It keeps your decisions (v21 boundaries, no fill by today's buildings, rule 1 off, single-pixel leapfrog kept), adds the one change that clearly improves consistency (`p2b` 50), and brings protected areas back with Pedro's 30 m exception, which removes built-up in empty reserves without erasing Río Grande. %s D gains built-up in the early years but loses that consistency, so filling with today's Overture should stay limited to 2020 (or off) unless the fill is dated.",
            CORR[CORR == e[["C"]]], { m <- sapply(c("Ref", "A", "B", "C", "D"), des); mn <- names(m)[round(m, 1) == round(min(m), 1)]
              sprintf("Its built-up that disappears between decades (%s km², %s of the decades' new built-up) is the lowest of the five%s.",
                      f1(des("C")), p0(des("C") / T("C")$nuevo_dec), if (length(mn) > 1) paste0(", tied with ", paste(setdiff(mn, "C"), collapse = ", ")) else "") }), "",
    "### Still open, in every run", "",
    sprintf("- **Leapfrog is high**: %s of the new built-up 1990–2020 in C (%s in Ref). Without patches under 1 ha it is %s, so isolated pixels explain only part of it. %s",
            p0(sal("C")), p0(sal("Ref")), p0(sal1("C")),
            if (nrow(saltos)) sprintf("Above 50 %% in %s (run C). Worth checking whether the v21 boundary, which reaches far out, is counting new villages and road-side built-up as leapfrog of the city.", paste(sprintf("%s (%s)", saltos$nombre, p0(saltos$sal / saltos$nuevo)), collapse = ", ")) else ""),
    sprintf("- **Rawson - Trelew keeps only %s of GISD30 2020**. Of GISD30's %s km² the rules remove %s km² as farmland with no building and %s km² as no building nearby (run C, 2020). This is likely the irrigated farmland of the lower Chubut valley, which GISD30 reads as built; if so the removal is right, but it needs a look on the map before using Rawson's numbers.",
            p0(raw$c20 / raw$g20), f1(F$gisd), f1(F$rem$oc), f1(F$rem$on)),
    sprintf("- **Below 80 %% of GISD30 in 2020** (run C): %s. Mostly the \"no building nearby\" rule; Overture's building coverage is thin in parts of the country (the Río Grande check showed it), so part of this can be real built-up with no mapped building. The fix is the one already proposed: count any building that touches a cell in step 21, which means rebuilding step 21 for all 31.",
            paste(sprintf("%s (%s)", bajos$nombre, p0(bajos$c20 / bajos$g20)), collapse = ", ")),
    "- **Built-up includes roads** in every table: in these findings, in each run's report and in the comparison `REPORTE.md` of step 48 (a road pixel is built).", "")
}
