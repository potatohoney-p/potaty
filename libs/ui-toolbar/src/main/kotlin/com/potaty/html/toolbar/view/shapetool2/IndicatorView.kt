/*
 * Copyright (c) 2023, tuanchauict
 * Copyright (c) 2026, Potaty
 */

@file:Suppress("FunctionName")

package com.potaty.html.toolbar.view.shapetool2

import androidx.compose.runtime.Composable
import com.potaty.ui.compose.ext.classes
import org.jetbrains.compose.web.attributes.ATarget
import org.jetbrains.compose.web.attributes.href
import org.jetbrains.compose.web.attributes.target
import org.jetbrains.compose.web.dom.A
import org.jetbrains.compose.web.dom.Div
import org.jetbrains.compose.web.dom.Span
import org.jetbrains.compose.web.dom.Text

@Composable
internal fun IndicatorView(isVisible: Boolean) {
    if (!isVisible) {
        return
    }
    Div(
        attrs = {
            classes("h-full", "justify-center", "mb-[200px]", "mt-7", "p-2.5")
        }
    ) {
        Span(
            attrs = {
                classes(
                    "text-[13px]",
                    "font-mono",
                    "text-[var(--shapetool-indicator-color)]",
                    "font-light",
                    "block",
                    "text-center",
                    "mx-2",
                    "my-[120px]"
                )
            }
        ) {
            Text("Select a shape for updating its properties here")
        }
    }
}

@Composable
internal fun FooterView() {
    Div(
        attrs = {
            classes(
                "py-2.5",
                "px-2",
                "flex",
                "justify-center",
                "items-center"
            )
        }
    ) {
        Span(
            attrs = {
                classes(
                    "leading-[14px]",
                    "text-sm",
                    "text-[var(--shapetool-footer-color)]",
                    "flex",
                    "items-center"
                )
            }
        ) {
            // The upstream footer linked to the MonoSketch repository. Keep a visible credit to
            // the editor's upstream project next to the Potaty name.
            Text("Potaty, based on")
            A(
                attrs = {
                    classes(
                        "ml-1",
                        "underline",
                        "text-[var(--shapetool-footer-color)]",
                        "hover:text-[var(--shapetool-footer-hover-color)]",
                        "active:text-[var(--shapetool-footer-active-color)]"
                    )
                    href("https://github.com/tuanchauict/MonoSketch")
                    target(ATarget.Blank)
                    attr("rel", "noopener noreferrer")
                }
            ) {
                Text("MonoSketch")
            }
        }
    }
}
