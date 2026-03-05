from hilux_data_acq.processors import Dummy_Processor

def test_dummy_processor():
    processor = Dummy_Processor()
    assert processor.get() == Dummy_Processor.initial_value
    
    processor.put(22)
    assert processor.get() == 22

    processor.put("abc")
    assert processor.get() == "abc"

    class Some_Class():
        pass

    some_class_instance = Some_Class()
    
    processor.put(some_class_instance)
    assert processor.get() == some_class_instance

    processor.reset()
    assert processor.get() == Dummy_Processor.initial_value
    
