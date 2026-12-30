import Builder
import UI
import Unpacker

def command():
    try:
        index: int = UI.main_book.index("current")
        if index == 0:
            if file := Builder.build():
                Builder.tree_view_reset()
                Builder.tree_view_add(None, file)
        elif index == 1:
            if file := Unpacker.unpack():
                Builder.tree_view_reset()
                Builder.tree_view_add(None, file)
    except Exception as e:
        UI.log_info(f"{type(e).__name__}: {e}")
        UI.unlock_run()


def main():

    Builder.log_info = UI.log_info
    Builder.can_build = UI.can_build
    Builder.get_text = UI.get_text
    Builder.get_save_path = UI.get_save_path
    Builder.size_x_getter = UI.size_x
    Builder.size_z_getter = UI.size_z
    Builder.config_1 = UI.config_1
    Builder.config_2 = UI.config_2
    Builder.color_getter = UI.combo
    Builder.add_size_tmp = UI.add_size_tmp
    Builder.lock_run = UI.lock_run
    Builder.unlock_run = UI.unlock_run
    Builder.tree_view = UI.tree_view

    Unpacker.log_info = UI.log_info
    Unpacker.can_build = UI.can_build_1
    Unpacker.get_structure_path = UI.get_structure_path
    Unpacker.get_save_path = UI.get_save_path_1
    (Unpacker.config_1,
     Unpacker.config_2,
     Unpacker.config_3) = UI.config_1_list
    Unpacker.lock_run = UI.lock_run
    Unpacker.unlock_run = UI.unlock_run

    UI.run_button.config(command=command)

    Builder.init()

    UI.mainloop()


if __name__ == "__main__":
    main()
