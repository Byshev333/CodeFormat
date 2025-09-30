package com.wangyin.ak47.common;

import com.wangyin.ak47.common.ClassFinder.ClassFinderFilter;
import java.io.IOException;
import java.util.List;
import java.util.zip.ZipException;
import org.junit.Assert;
import org.junit.Test;

public class ClassFinderlTest {

  @Test
  public void testme() throws ZipException, IOException {
    List<Class<?>> list1 =
        ClassFinder.findClassesInJars(
            "",
            new ClassFinderFilter() {
              @Override
              public boolean accept(Class<?> clazz) {
                return clazz.getName().endsWith("Handler");
              }
            });
    Assert.assertTrue(list1.isEmpty());
  }
}
