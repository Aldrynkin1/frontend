import { useState } from "react";
import { Text, View, StyleSheet, Button, TextInput } from "react-native";
import { useSafeAreaFrame } from "react-native-safe-area-context";

import { styles } from './styles'

export default function Index() {
  const [count, setCount] = useState<number>(0);
  const [text, setText] = useState<string>('');

  return (
    <View style={styles.container}>
      <View style={styles.text_box}>
        <Text style={styles.text_style}>Touches: {count}</Text>
      </View>
      <Button title="touch for more count" onPress={() => setCount(count + 1)} />

      <TextInput placeholder="Input text" style={styles.input_text_box} onChangeText={(() => setText(text))}></TextInput>
      <Button title="touch for clean input field" onPress={(() => setText(''))}></Button>
    </View>
  );
}

