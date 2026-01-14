document.addEventListener("DOMContentLoaded", () => {
    const table = document.querySelector("#myHall");
    const hall = document.getElementById("hall-grid");

    if (!table || !hall) {
        console.error("Не найден источник данных зала");
        return;
    }

    // Проходим по строкам старой таблицы
    [...table.rows].forEach((tr, rowIndex) => {

        // Контейнер ряда (центрируется CSS-ом)
        const row = document.createElement("div");
        row.className = "hall-row";

        // Grid одного ряда
        const grid = document.createElement("div");
        grid.className = "hall-row__grid";
        grid.style.gridTemplateColumns = `repeat(${tr.cells.length}, 34px)`;

        // Проходим по ячейкам строки
        [...tr.cells].forEach((td, colIndex) => {

            // ===== МЕСТО =====
            if (td.classList.contains("place")) {
                const seat = document.createElement("button");
                seat.className = "seat free";
                seat.textContent = td.textContent.trim();

                // сохраняем координаты (на будущее)
                seat.dataset.row = td.dataset.row ?? rowIndex;
                seat.dataset.col = td.dataset.col ?? colIndex;

                // ключевой момент геометрии
                seat.style.gridColumn = colIndex + 1;

                seat.addEventListener("click", () => {
                    seat.classList.toggle("selected");
                });

                grid.appendChild(seat);
                return;
            }

            // ===== ТЕКСТ (Партер, Балкон, Сцена и т.д.) =====
            if (td.classList.contains("text")) {
                const label = document.createElement("div");
                label.className = "hall-text";
                label.textContent = td.textContent.trim();
                label.style.gridColumn = colIndex + 1;

                // подчёркиваем сцену
                if (label.textContent.toUpperCase().includes("СЦЕН")) {
                    label.classList.add("scene");
                }

                grid.appendChild(label);
                return;
            }

            // ===== ПУСТОТА =====
            // пустые td не добавляем,
            // но grid уже знает количество колонок
        });

        row.appendChild(grid);
        hall.appendChild(row);
    });
});
